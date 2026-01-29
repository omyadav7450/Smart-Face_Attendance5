import cv2, os, pickle, pandas as pd
from datetime import datetime
from deepface import DeepFace
import numpy as np

BASE_DIR=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
DATA_DIR=os.path.join(BASE_DIR,"data")
STUDENT_DIR=os.path.join(DATA_DIR,"students")
TEACHER_DIR=os.path.join(DATA_DIR,"teachers")
CELEB_DIR=os.path.join(DATA_DIR,"celebrities")
UNKNOWN_DIR=os.path.join(DATA_DIR,"unknown")
ATT_DIR=os.path.join(BASE_DIR,"attendance")
MODEL_DIR=os.path.join(BASE_DIR,"models")
os.makedirs(ATT_DIR,exist_ok=True)

# Load embeddings
with open(os.path.join(MODEL_DIR,"student_model.pkl"),"rb") as f: student_emb=pickle.load(f)
with open(os.path.join(MODEL_DIR,"teacher_model.pkl"),"rb") as f: teacher_emb=pickle.load(f)
with open(os.path.join(MODEL_DIR,"celeb_model.pkl"),"rb") as f: celeb_emb=pickle.load(f)

attendance_today={}

def mark_attendance(person_id,role):
    now=datetime.now()
    time_str=now.strftime("%H:%M:%S")
    if person_id not in attendance_today:
        attendance_today[person_id]={"Role":role,"Time":time_str,"Status":"P"}
        print(f"{person_id} marked {role} at {time_str}")

def buzzer_alert(reason="Unknown"):
    print(f"BUZZER ALERT: {reason}")
    # Send signal to Arduino via pyserial here

def cosine_similarity(v1,v2):
    v1=np.array(v1)
    v2=np.array(v2)
    return np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2))

def recognize_face(face_img, category_emb):
    try:
        rep=DeepFace.represent(face_img,enforce_detection=False)[0]["embedding"]
        max_sim=0
        match=None
        for path,emb in category_emb.items():
            sim=cosine_similarity(rep,emb)
            if sim>max_sim: max_sim=sim; match=path
        if max_sim>0.6: return os.path.basename(os.path.dirname(match))
    except: pass
    return None

def main():
    cam=cv2.VideoCapture(0)
    unknown_count=1
    face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    
    frame_count = 0
    while True:
        ret, frame=cam.read()
        if not ret: continue
        frame_count += 1
        if frame_count % 5 != 0:
         continue  # process every 5th frame only
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=face_cascade.detectMultiScale(gray,1.3,5)
        for (x,y,w,h) in faces:
            roi=frame[y:y+h,x:x+w]
            name=recognize_face(roi,student_emb)
            role="Student"
            if name is None:
                name=recognize_face(roi,teacher_emb)
                role="Teacher"
            if name is None:
                name=recognize_face(roi,celeb_emb)
                role="Celebrity"
            if name is None:
                name=f"Person{unknown_count}"
                role="Unknown"
                unknown_count+=1
                buzzer_alert("Unknown detected")
                event_folder=os.path.join(UNKNOWN_DIR,"NormalDay")
                os.makedirs(event_folder,exist_ok=True)
                att_path=os.path.join(event_folder,f"{datetime.now().strftime('%Y-%m-%d')}.xlsx")
                df=pd.DataFrame([[name,datetime.now().strftime("%H:%M:%S")]],columns=["ID","Time"])
                if os.path.exists(att_path):
                    df2=pd.read_excel(att_path)
                    df=pd.concat([df2,df])
                df.to_excel(att_path,index=False)
            if role in ["Student","Teacher"]:
                mark_attendance(name,role)
            color=(0,255,0) if role in ["Student","Teacher"] else (0,0,255)
            cv2.rectangle(frame,(x,y),(x+w,y+h),color,2)
            cv2.putText(frame,name,(x,y-5),cv2.FONT_HERSHEY_SIMPLEX,1,color,2)
        cv2.imshow("Attendance",frame)
        if cv2.waitKey(1) & 0xFF==ord("q"): break
    
    cam.release()
    cv2.destroyAllWindows()
    
    today_str=datetime.now().strftime("%Y-%m-%d")
    for role in ["Student","Teacher"]:
        att_path=os.path.join(ATT_DIR,role.lower()+"s",f"{today_str}.xlsx")
        os.makedirs(os.path.dirname(att_path),exist_ok=True)
        df=pd.DataFrame.from_dict({k:v for k,v in attendance_today.items() if v["Role"]==role},orient="index")
        df.to_excel(att_path)
        print(f"{role} attendance saved at {att_path}")

if __name__=="__main__":
    main()
