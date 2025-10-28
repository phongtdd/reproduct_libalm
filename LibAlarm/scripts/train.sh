#!/usr/bin/env bash
set -e
set -x

echo "Starting LibAlarm fine-tuning..."

MODEL_NAME=${1:-"lmsys/vicuna-7b-v1.5"}
TRAIN_PATH=${2:-"data/VulLib/train.json"}
TEST_PATH=${3:-"data/VulLib/test.json"}

# Run the training inside container or local env
python3 train.py \
  --model "$MODEL_NAME" \
  --train_path "$TRAIN_PATH" \
  --test_path "$TEST_PATH" \

echo "Fine-tuning completed!"
