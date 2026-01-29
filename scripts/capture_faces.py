import cv2, os
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
STUDENT_DIR = os.path.join(DATA_DIR, "students")
TEACHER_DIR = os.path.join(DATA_DIR, "teachers")
CELEB_DIR = os.path.join(DATA_DIR, "celebrities")

def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

def capture_images(folder_path, person_name):
    cam = cv2.VideoCapture(0)
    count = 0
    create_folder(folder_path)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    print(f"Capturing 50 images for {person_name}. Press 'q' to stop early.")

    while count < 50:
        ret, frame = cam.read()
        if not ret:
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face_img = frame[y:y+h, x:x+w]
            cv2.imwrite(
                os.path.join(folder_path, f"{person_name}_{count}.jpg"),
                face_img
            )
            count += 1
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.imshow("Capture", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    print(f"{count} images captured for {person_name}")

# ---------- CSV BASED (STUDENT / TEACHER) ----------
def select_person_from_csv(base_dir):
    csv_files = []
    for root, dirs, files in os.walk(base_dir):
        for f in files:
            if f.endswith(".csv"):
                csv_files.append(os.path.join(root, f))

    if not csv_files:
        print("❌ No CSV files found!")
        return

    for i, f in enumerate(csv_files):
        print(f"{i}. {f}")

    sel = int(input("Select CSV by number: "))
    df = pd.read_csv(csv_files[sel])

    for i, r in df.iterrows():
        print(f"{i}. {r['Name']}")

    ind = int(input("Select person by number: "))
    name = df.at[ind, 'Name']

    folder_path = os.path.join(
        os.path.dirname(csv_files[sel]),
        name.replace(" ", "_")
    )

    capture_images(folder_path, name)

# ---------- CELEBRITY (NO CSV) ----------
def capture_celebrity():
    name = input("Enter celebrity name: ").strip().replace(" ", "_")
    folder_path = os.path.join(CELEB_DIR, name)
    capture_images(folder_path, name)

def main():
    while True:
        print("\n--- Capture Faces ---")
        print("1. Student")
        print("2. Teacher")
        print("3. Celebrity")
        print("4. Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            select_person_from_csv(STUDENT_DIR)

        elif choice == "2":
            select_person_from_csv(TEACHER_DIR)

        elif choice == "3":
            capture_celebrity()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
 