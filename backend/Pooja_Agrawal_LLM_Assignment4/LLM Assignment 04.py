import torch
import gc
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, BitsAndBytesConfig
from peft import LoraConfig, get_peft_model
from datasets import load_dataset
from trl import SFTTrainer

def print_gpu_memory(label):
    """Tracks peak memory usage natively on your local GPU."""
    if torch.cuda.is_available():
        peak_memory = torch.cuda.max_memory_allocated() / (1024 ** 3)
        print(f"[{label}] Peak GPU Memory Usage: {peak_memory:.2f} GB")
    else:
        print("WARNING: CUDA is not available! Ensure you have an NVIDIA GPU.")

def flush_memory():
    """Clears GPU memory between experiments to prevent Out-Of-Memory crashes."""
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats()

def format_instruction(sample):
    """Formats the Alpaca dataset into a single prompt string."""
    if sample.get('input', ''):
        text = f"User: {sample['instruction']} {sample['input']}\nAssistant: {sample['output']}"
    else:
        text = f"User: {sample['instruction']}\nAssistant: {sample['output']}"
    return {"text": text}

def main():
    if not torch.cuda.is_available():
        print("CRITICAL ERROR: No GPU detected. Exiting script.")
        return

    print("--- 1. Loading Dataset ---")
    # Using a 500-sample subset for a fast local experiment
    dataset = load_dataset("yahma/alpaca-cleaned", split="train[:500]")
    dataset = dataset.map(format_instruction)

    # We use TinyLlama-1.1B as it fits the 1B requirement and requires no special access keys
    MODEL_ID = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    tokenizer.pad_token = tokenizer.eos_token

    # ==========================================
    # EXPERIMENT 1: STANDARD LoRA (16-bit)
    # ==========================================
    print("\n========== EXPERIMENT 1: STANDARD LoRA ==========")
    flush_memory()

    model_lora = AutoModelForCausalLM.from_pretrained(
        MODEL_ID,
        torch_dtype=torch.float16,
        device_map="auto"
    )

    lora_config = LoraConfig(
        r=8,
        lora_alpha=16,
        target_modules=["q_proj", "v_proj"],
        bias="none",
        task_type="CAUSAL_LM"
    )

    model_lora = get_peft_model(model_lora, lora_config)
    print("\nLoRA Trainable Parameters:")
    model_lora.print_trainable_parameters()

    training_args = TrainingArguments(
        output_dir="./results_lora",
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        learning_rate=2e-4,
        num_train_epochs=2,
        logging_steps=10,
        optim="adamw_torch",
        fp16=True,
        report_to="none" # Prevents wandb login prompts locally
    )

    trainer_lora = SFTTrainer(
        model=model_lora,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=256,
        args=training_args,
    )

    print("\nTraining Standard LoRA...")
    trainer_lora.train()
    
    print("\n--- LoRA Metrics ---")
    lora_loss = trainer_lora.state.log_history[-2]['loss'] if len(trainer_lora.state.log_history) > 1 else 0
    print(f"Final Training Loss: {lora_loss:.4f}")
    print_gpu_memory("LoRA")

    model_lora.save_pretrained("lora_adapter")

    # Destroy the 16-bit model and wipe the VRAM clean for the next test
    del model_lora, trainer_lora
    flush_memory()


    # ==========================================
    # EXPERIMENT 2: QLoRA (4-bit nf4)
    # ==========================================
    print("\n========== EXPERIMENT 2: QLoRA (4-bit) ==========")
    
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16
    )

    model_qlora = AutoModelForCausalLM.from_pretrained(
        MODEL_ID,
        quantization_config=bnb_config,
        device_map="auto"
    )

    model_qlora = get_peft_model(model_qlora, lora_config)
    print("\nQLoRA Trainable Parameters:")
    model_qlora.print_trainable_parameters()

    training_args.output_dir = "./results_qlora"

    trainer_qlora = SFTTrainer(
        model=model_qlora,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=256,
        args=training_args,
    )

    print("\nTraining QLoRA...")
    trainer_qlora.train()

    print("\n--- QLoRA Metrics ---")
    qlora_loss = trainer_qlora.state.log_history[-2]['loss'] if len(trainer_qlora.state.log_history) > 1 else 0
    print(f"Final Training Loss: {qlora_loss:.4f}")
    print_gpu_memory("QLoRA")

    model_qlora.save_pretrained("qlora_adapter")


    # ==========================================
    # 3. INFERENCE COMPARISON
    # ==========================================
    print("\n========== INFERENCE COMPARISON ==========")
    test_prompts = [
        "User: Explain the difference between LoRA and QLoRA in one sentence.\nAssistant:",
        "User: Write a python function to reverse a string.\nAssistant:",
        "User: What are the primary colors?\nAssistant:"
    ]

    model_qlora.eval()
    for prompt in test_prompts:
        inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
        with torch.no_grad():
            outputs = model_qlora.generate(
                **inputs, 
                max_new_tokens=50, 
                temperature=0.7,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id
            )
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        print(f"\nPrompt: {prompt.split('Assistant:')[0].strip()}")
        print(f"Response: {response.split('Assistant:')[1].strip()}")
        print("-" * 40)

if __name__ == "__main__":
    main()