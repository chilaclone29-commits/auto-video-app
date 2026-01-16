import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import random

class AutoVideoApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Auto Video App with VoiceVox Effects")
        
        self.label = tk.Label(master, text="No video selected")
        self.label.pack(pady=10)

        self.load_button = tk.Button(master, text="Load Video", command=self.load_video)
        self.load_button.pack(pady=10)

        self.apply_effects_button = tk.Button(master, text="Apply Random Effects", command=self.apply_random_effects)
        self.apply_effects_button.pack(pady=10)

        self.video_path = None

    def load_video(self):
        self.video_path = filedialog.askopenfilename(filetypes=[("Video Files", "*.mp4;*.avi;*.mov")])
        if self.video_path:
            self.label.config(text=f"Loaded Video: {self.video_path}")

    def apply_random_effects(self):
        if not self.video_path:
            messagebox.showerror("Error", "Please load a video first.")
            return

        effects = ["brightness", "contrast", "blur", "sharpen"]
        selected_effect = random.choice(effects)
        
        cap = cv2.VideoCapture(self.video_path)
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        out = cv2.VideoWriter('output_video.avi', fourcc, 20.0, (640, 480))

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            if selected_effect == "brightness":
                frame = cv2.convertScaleAbs(frame, alpha=1.2, beta=30)
            elif selected_effect == "contrast":
                frame = cv2.convertScaleAbs(frame, alpha=2, beta=0)
            elif selected_effect == "blur":
                frame = cv2.GaussianBlur(frame, (15, 15), 0)
            elif selected_effect == "sharpen":
                kernel = np.array([[0, -1, 0], [-1, 5,-1], [0, -1, 0]])
                frame = cv2.filter2D(frame, -1, kernel)

            out.write(frame)

        cap.release()
        out.release()
        messagebox.showinfo("Success", f"Applied {selected_effect} effect. Output saved as output_video.avi")

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoVideoApp(root)
    root.mainloop()