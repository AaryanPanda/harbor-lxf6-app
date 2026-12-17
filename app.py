import math
import os

import gradio as gr


def calc(nums: str) -> dict:
    """Return the floored range (max - min) of a comma-separated list of numbers."""
    n = [float(x) for x in str(nums).replace(" ", "").split(",") if x.strip()]
    r = math.floor(max(n) - min(n)) if n else 0
    return {"code": "TDSH-30E970", "range": r}


demo = gr.Interface(fn=calc, inputs="text", outputs="json", api_name="calc")

if __name__ == "__main__":
    # Render sets PORT; listen on all interfaces so its proxy can reach the app.
    demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
