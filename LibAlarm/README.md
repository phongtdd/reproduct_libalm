# LibAlarm

## Build Docker Image

From the project root:

```bash
docker build -t LibAlarm .
```

This creates an image named **`vicuna-train`** with all dependencies preinstalled.

---

## Run Fine-Tuning

To start fine-tuning Vicuna-13B (or LLaMA), run:

```bash
docker run --gpus all -it \
  -v $(pwd):/workspace \
  LibAlarm \
  bash train.sh
```

## Output

After training, LoRA checkpoints are automatically saved under:

```
lora-checkpoint/
```

You can then use them for inference or merge them into the base Vicuna model.

---

## Run Inference or Testing

To evaluate or test after fine-tuning:

```bash
docker run --gpus all -it \
  -v $(pwd):/workspace \
  LibAlarm \
  bash test.sh
```

---