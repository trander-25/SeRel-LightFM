import json
import os

files = [
    r"d:\MyProject\MXH-project\mxh-project\baseline\ItemKNN-Baseline.ipynb",
    r"d:\MyProject\MXH-project\mxh-project\baseline\Lightfm-Baseline.ipynb",
    r"d:\MyProject\MXH-project\mxh-project\baseline\Popularity-Baseline.ipynb",
    r"d:\MyProject\MXH-project\mxh-project\Lightfm_proposed.ipynb"
]

with open('extracted_notebooks.txt', 'w', encoding='utf-8') as out_f:
    for fpath in files:
        if not os.path.exists(fpath):
            out_f.write(f"File not found: {fpath}\n")
            continue
        with open(fpath, 'r', encoding='utf-8') as f:
            nb = json.load(f)
        out_f.write(f"--- Notebook: {os.path.basename(fpath)} ---\n")
        for cell in nb.get('cells', []):
            cell_type = cell.get('cell_type')
            source = "".join(cell.get('source', []))
            if cell_type == 'markdown':
                out_f.write(f"MARKDOWN:\n{source}\n\n")
            elif cell_type == 'code':
                if not source.strip(): continue
                out_f.write(f"CODE:\n{source}\n")
                outputs = cell.get('outputs', [])
                for out in outputs:
                    if out.get('output_type') == 'stream':
                        out_f.write("OUTPUT (Stream):\n")
                        out_f.write("".join(out.get('text', [])))
                        out_f.write("\n")
                    elif out.get('output_type') == 'execute_result':
                        data = out.get('data', {})
                        if 'text/plain' in data:
                            out_f.write("OUTPUT (Result):\n")
                            out_f.write("".join(data['text/plain']))
                            out_f.write("\n")
                    elif out.get('output_type') == 'display_data':
                        data = out.get('data', {})
                        if 'text/plain' in data:
                            out_f.write("OUTPUT (Display):\n")
                            out_f.write("".join(data['text/plain']))
                            out_f.write("\n")
                out_f.write("-" * 40 + "\n")
        out_f.write("=" * 80 + "\n")
