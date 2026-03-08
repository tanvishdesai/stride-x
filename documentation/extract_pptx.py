from pptx import Presentation
from pptx.util import Inches, Pt, Emu
import sys

prs = Presentation(r'c:\Users\DELL\Desktop\code_playground\StrideX\documentation\StrideX Project Presentation.pptx')

output = []
output.append(f"Total slides: {len(prs.slides)}")
output.append(f"Slide dimensions: {prs.slide_width} x {prs.slide_height}")

for i, slide in enumerate(prs.slides):
    output.append(f"\n{'='*60}")
    output.append(f"SLIDE {i+1} (layout: {slide.slide_layout.name}, shapes: {len(slide.shapes)})")
    
    for j, shape in enumerate(slide.shapes):
        tp = str(shape.shape_type)
        nm = shape.name
        
        if shape.shape_type == 13:
            output.append(f"  Shape {j} [{nm}]: PICTURE")
        elif hasattr(shape, 'text_frame'):
            texts = []
            for para in shape.text_frame.paragraphs:
                if para.text.strip():
                    texts.append(para.text.strip())
                    for run in para.runs:
                        f = run.font
                        try:
                            c = str(f.color.rgb) if f.color and f.color.type else 'inherited'
                        except:
                            c = 'inherited'
                        if run.text.strip():
                            output.append(f"    Run: '{run.text[:100]}' font={f.name} size={f.size} bold={f.bold} color={c}")
            if texts:
                output.append(f"  Shape {j} [{nm}] ({tp}):")
                for t in texts:
                    output.append(f"    Text: '{t[:200]}'")
            else:
                output.append(f"  Shape {j} [{nm}] ({tp}): (empty)")
        else:
            output.append(f"  Shape {j} [{nm}] ({tp}): (no text frame)")

with open(r'c:\Users\DELL\Desktop\code_playground\StrideX\documentation\pptx_output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output))

print("Done - output written to pptx_output.txt")
