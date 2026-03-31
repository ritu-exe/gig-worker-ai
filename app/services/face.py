from deepface import DeepFace


def compare_faces(img1_path, img2_path):
    try:
        result = DeepFace.verify(
            img1_path,
            img2_path,
            enforce_detection=False  # important for screenshots
        )

        return {
            "match": result["verified"],
            "confidence": round(1 - result["distance"], 2)
        }

    except Exception as e:
        return {
            "match": False,
            "confidence": 0,
            "error": str(e)
        }