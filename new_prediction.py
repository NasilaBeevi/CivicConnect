#
# from PIL import Image
# import numpy as np
# from tensorflow.keras.models import load_model
#
# model = load_model('v3.keras')
# image_path = r'1 - Copy (2).PNG'
#
# new_size = (224, 224)
#
# # Load image and convert to RGB to remove alpha channel (4th channel)
# image = Image.open(image_path).convert("RGB")
#
# # Resize
# resized_image = image.resize(new_size)
#
# # Convert to array
# image_array = np.array(resized_image, dtype=float)
#
# # Expand dims for batch size
# image_array = np.expand_dims(image_array, axis=0)
#
# # Predict
# prediction = model.predict(image_array)
#
# print("Prediction:", prediction)
# predicted_class = np.argmax(prediction[0])
# confidence = float(np.max(prediction[0]))
#
# print(f"Predicted Class Index: {predicted_class}")
# print(f"Confidence: {confidence:.2f}")



import tensorflow as tf
import numpy as np

from tensorflow.keras.models import load_model
def predict_fn(img):

    # ---------- Load Model ----------
    # model_path = r"C:\Users\Devika P K\PycharmProjects\quickfixsort\model/output_graph.h5"  # or .keras
    model_path = r"C:\Users\nasil\PycharmProjects\CivicConnect\model\output_graph.h5"  # or .keras
    # labels_path = r"C:\Users\Devika P K\PycharmProjects\quickfixsort\model/output_labels.txt"
    labels_path = r"C:\Users\nasil\PycharmProjects\CivicConnect\model\output_labels.txt"

    print("Loading model...")
    model = load_model(model_path)
    print("Model loaded successfully!")


    # ---------- Load Labels ----------
    with open(labels_path, 'r') as f:
        labels = [line.strip() for line in f.readlines()]


    # ---------- Prediction Function ----------
    def predict_image(model, image_path, labels):
        image_data = tf.io.read_file(image_path)
        image = tf.image.decode_image(image_data, channels=3)
        image = tf.image.resize(image, [224, 224])
        image = image / 255.0
        image = tf.expand_dims(image, axis=0)

        preds = model.predict(image)
        top_id = np.argmax(preds[0])
        label = labels[top_id]
        confidence = float(preds[0][top_id])

        print("\n=== Prediction Result ===")
        print(f"Image: {image_path}")
        print(f"Predicted Class : {label}")
        print(f"Confidence      : {confidence:.4f}")

        return label, confidence


    # ---------- Test Prediction ----------
    test_img = img

    return predict_image(model, test_img, labels)


# print(predict_nail_fn(r"C:\Users\Devika P K\PycharmProjects\quickfixsort\media\scaled_01d8b21c-a117-4951-9986-440dccde67da2885795939515383123.jpg"))