# from Vicuna import Vicuna_Lora

# llm = Vicuna_Lora("lmsys/vicuna-13b-v1.5")

# llm.prepared()
# llm.load_data(train_path="data/Vullib/train.json", test_path="data/Vullib/test.json")
# llm.train()


import argparse

from Vicuna import Vicuna_Lora


def train():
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

    llm = Vicuna_Lora(args.model)
    llm.prepared()
    llm.load_data(train_path=args.train_path, test_path=args.test_path)
    llm.train()


if __name__ == "__main__":
    train()
