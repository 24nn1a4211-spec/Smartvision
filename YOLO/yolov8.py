import os
from ultralytics import YOLO
from PIL import Image
import matplotlib.pyplot as plt

model = YOLO("yolov8n.pt")

image_path = "Love that confidence reflecting through his smile after scoring the winning knock for India 🇮🇳❤️.jpg" 
if not os.path.exists(image_path):
    raise FileNotFoundError(f"The specified file is not available")

results = model(image_path)
results = results[0]

annotated_img = results.plot()
annotated_img_rgb = annotated_img[..., ::-1]

plt.figure(figsize=(10, 8))
plt.imshow(annotated_img_rgb)
plt.axis('off')
plt.show()

output_path = "output.jpg"
Image.fromarray(annotated_img_rgb).save(output_path)
print(f"Annotated image saved to: {output_path}")

print("Detection results:")
print("_" * 30)

boxes = results.boxes
if len(boxes) == 0:
    print("No object detected.")
else:
    for i, box in enumerate(boxes, start=1):
      class_id = int(box.cls[0])
      class_name = model.names[class_id]
      confidence = float(box.conf[0])
      x1, y1, x2, y2 = box.xyxy[0].tolist()
    
    print(f"object {i}:")
    print(f"Class ID: {class_id} ({class_name})")
    print(f"confidence: {confidence:.2f}")
    print(f"boundings Box: ({x1:.1f}, {y1:.1f}), ({x2:.1f}, {y2:.1f})")
    print("_" * 30)    