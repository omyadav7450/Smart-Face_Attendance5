import os, pickle
from deepface import DeepFace

BASE_DIR=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
DATA_DIR=os.path.join(BASE_DIR,"data")
MODEL_DIR=os.path.join(BASE_DIR,"models")
os.makedirs(MODEL_DIR,exist_ok=True)

def compute_embeddings(category_folder, save_name):
    embeddings={}
    for root,dirs,files in os.walk(category_folder):
        for f in files:
            if f.endswith(".jpg"):
                path=os.path.join(root,f)
                try:
                    obj=DeepFace.represent(img_path=path,model_name='Facenet',enforce_detection=False)
                    embeddings[path]=obj[0]["embedding"]
                except: pass
    with open(os.path.join(MODEL_DIR,save_name+".pkl"),"wb") as file:
        pickle.dump(embeddings,file)
    print(f"{save_name} embeddings saved.")

def main():
    compute_embeddings(os.path.join(DATA_DIR,"students"),"student_model")
    compute_embeddings(os.path.join(DATA_DIR,"teachers"),"teacher_model")
    compute_embeddings(os.path.join(DATA_DIR,"celebrities"),"celeb_model")

if __name__=="__main__":
    main()
print("Training completed!")
