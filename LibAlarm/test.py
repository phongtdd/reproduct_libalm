# from Vicuna import Vicuna_Lora

# llm = Vicuna_Lora("Vicuna-13B")
# llm.test(lora_weights= "lora-checkpoint/total_13B_fixed/checkpoint-2300",
#          train_path = "data/Vullib/train.json",
#          test_path = "data/Vullib/test.json",
#          output_dir = 'data/LLM_result/output_13B_512.txt')

import argparse
import os

from Vicuna import Vicuna_Lora


def find_single_checkpoint(base_dir="lora-checkpoint/total_13B_fixed"):
    if not os.path.exists(base_dir):
        raise FileNotFoundError(f"Directory not found: {base_dir}")

    subdirs = [
        d
        for d in os.listdir(base_dir)
        if os.path.isdir(os.path.join(base_dir, d)) and d.startswith("checkpoint-")
    ]

    if not subdirs:
        raise FileNotFoundError(f"No checkpoint-* folder found in {base_dir}")
    if len(subdirs) > 1:
        print(f"Multiple checkpoints found, using the first: {subdirs[0]}")

    checkpoint_path = os.path.join(base_dir, subdirs[0])
    print(f"Using LoRA weights from: {checkpoint_path}")
    return checkpoint_path


def test():
    parser = argparse.ArgumentParser(description="Fine-tune Vicuna with LoRA")

    parser.add_argument(
        "--model",
        type=str,
        default="lmsys/vicuna-13b-v1.5",
        help="Model name or path from HuggingFace",
    )

    parser.add_argument(
        "--train_path",
        type=str,
        default="data/VulLib/train.json",
        help="Path to training data file",
    )

    parser.add_argument(
        "--test_path",
        type=str,
        default="data/VulLib/test.json",
        help="Path to test data file",
    )

    args = parser.parse_args()
    lora_weights = find_single_checkpoint()

    llm = Vicuna_Lora(args.model)
    llm.test(
        lora_weights=lora_weights,
        train_path=args.train_path,
        test_path=args.test_path,
        output_dir="data/LLM_result/output_13B_512.txt",
    )


if __name__ == "__main__":
    test()
