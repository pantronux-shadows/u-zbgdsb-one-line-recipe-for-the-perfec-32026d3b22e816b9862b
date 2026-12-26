import os

TEXT = "Whisk 1 cup flour to 1 cup buttermilk (1:1), 1 tsp baking soda plus 1 tsp baking powder, rest 15 minutes, pan medium-hot, flip when bubbles pop and stay open, trick: fold in beaten egg white last."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
