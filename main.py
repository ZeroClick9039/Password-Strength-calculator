import customtkinter as  ck 
import re
import math
import random
import string

class pass_gen(ck.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        self.generate_label = ck.CTkLabel(self,text="Generate Password",font=("Calibri",30,"bold"),text_color="skyblue")
        self.generate_label.grid(row=0, column=0,padx=12,pady=11,sticky="n")
        
        self.gen_entry = ck.CTkEntry(self)
        self.gen_entry.grid(row=1,column=0,padx=10, pady=(0, 10),sticky="ew", columnspan=2)
        
        self.gen_btn = ck.CTkButton(self, text="Generate",command=self.generate_password)
        self.gen_btn.grid(row=2,column=0,padx=10, pady=10)
 
        
    def generate_password(self):
       
        lowercase = random.choice(string.ascii_lowercase)
        uppercase = random.choice(string.ascii_uppercase)
        digit     = random.choice(string.digits)
        special   = random.choice(string.punctuation)

        # Fill the rest with random characters
        remaining = random.choices(string.ascii_letters + string.digits + string.punctuation, k=10)

        # Combine and shuffle
        password_list = list(lowercase + uppercase + digit + special + ''.join(remaining))
        random.shuffle(password_list)

        password = ''.join(password_list)


        self.gen_entry.delete(0, "end")
        self.gen_entry.insert(0, password)

    
class Application(ck.CTk):
    
    def __init__(self):
        super().__init__()
        self.geometry("600x700")
        self.title("Password Strength Checker")
        self.configure(fg_color='#1f1f1f')
        
        # Make the root window responsive
        self.grid_columnconfigure(1, weight=1)
        
        # ==== Main Frame ====    
        self.frame_1 = ck.CTkFrame(self)
        self.frame_1.grid(row=0, column=0,columnspan=2, padx=10, pady=(10,0), sticky="nsew")
        self.frame_1.grid_columnconfigure(0, weight=1)
        
        # ==== Title ====
        self.label_1 =  ck.CTkLabel(self.frame_1, text="🔐 Password Strength Checker",font=("Calibri", 30,"bold"), text_color='skyblue')
        self.label_1.grid(row=0,column=0,columnspan=2,padx=20, pady=(10,20),sticky="n")
        
        # === Password Entry ===
        self.pass_entry = ck.CTkEntry(self.frame_1, show="*")
        self.pass_entry.grid(row=1,column=0,padx=10, pady=(0, 10),sticky="ew", columnspan=2)
        
        # ==== Hide and Show button ====
        self.show_password = False
        self.shw_hid_btn = ck.CTkButton(self.frame_1, text="Show",width=80,command=self.toggle_password)
        self.shw_hid_btn.grid(row=2,column=0,padx=10,pady=10, sticky="e")
        
        # ==== Check Button ==== 
        self.check_btn = ck.CTkButton(self.frame_1, text="Check", command=self.run_all)
        self.check_btn.grid(row=2,column=1,padx=10,pady=10, sticky="w")
        
        # ==== Result Frame
        self.result_frame = ck.CTkFrame(self.frame_1)
        self.result_frame.grid(row=3, column=0, columnspan=2, pady=(10,0), sticky="ew")
        self.result_frame.grid_columnconfigure(0, weight=1)
        
        # ==== Info Labels ====
        self.char_label = ck.CTkLabel(self.result_frame, text="", anchor="w")
        self.char_label.grid(row=0, column=0, sticky="w", padx=10, pady=3)
        
        self.uppercase_label = ck.CTkLabel(self.result_frame,text="", anchor="w")
        self.uppercase_label.grid(row=1, column=0, sticky="w", padx=10, pady=3)
        
        self.numbers_label = ck.CTkLabel(self.result_frame, text="", anchor="w")
        self.numbers_label.grid(row=2,column=0,sticky="w",padx=10, pady=3)
        
        self.spec_Char_label = ck.CTkLabel(self.result_frame, text="", anchor="w")
        self.spec_Char_label.grid(row=3,column=0, sticky="w", padx=10, pady=3)
        
        self.entropy_label = ck.CTkLabel(self.result_frame , text="", anchor="w")
        self.entropy_label.grid(row=4,column=0, sticky="w", padx=10, pady=3)
        
        self.bruteforce_label = ck.CTkLabel(self.result_frame, text="", anchor = "w")
        self.bruteforce_label.grid(row=5,column=0, sticky="w",padx=10,pady=3)
        
        self.strength_label = ck.CTkLabel(self.result_frame, text="", anchor = "center")
        self.strength_label.grid(row=6,column=0, sticky="ew", padx=10, pady=3)
        
        # ==== Generate Password =====
        
        self.generate_frame = pass_gen(self)
        self.generate_frame.grid(row=3,column=0,columnspan=2,padx=10,pady=(10,0),sticky="nsew")
        self.generate_frame.grid_columnconfigure(0, weight=1)
        
    def characters_check(self, text):
        if len(text) > 9:
            self.char_label.configure(text="✅ Minimum 10 Characters", text_color="green")
            return 1
        else:
            self.char_label.configure(text="❌ Minimum 10 Characters", text_color="red")
            return 0
        
    def uppercase_check(self, text):
        if len(re.findall(r"[A-Z]", text)) >= 3:
            self.uppercase_label.configure(text="✅ At least 3 Uppercase Letters", text_color="green")
            return 1
        else:
            self.uppercase_label.configure(text="❌ At least 3 Uppercase Letters", text_color="red")  
            return 0
        
    def numbers_check(self, text):
        if len(re.findall(r"[0-9]", text)) >=3:
            self.numbers_label.configure(text="✅ At least 3 Numbers", text_color="green")
            return 1
        else:
            self.numbers_label.configure(text="❌ At least 3 Numbers", text_color="red")
            return 0
        
    def special_char_check(self, text):
        if len(re.findall(r"[!@#$%^&*(),.?\":{}|<>/;'+]",text)) >= 2:
            self.spec_Char_label.configure(text="✅ At least 2 Special Characters", text_color="green")
            return 1
        else:
            self.spec_Char_label.configure(text="❌ At least 2 Special Characters", text_color="red")
            return 0
    
    def calculate_entropy(self,text):
        charset = 0
        length = len(text)
        if len(re.findall(r"\d",text)) >= 1:
            charset += 10
        if len(re.findall(r"[A-Z]",text)) >= 1:
            charset += 26
        if len(re.findall(r"[!@#$%^&*(),.?\":{}|<>/;'+]", text)) >= 1:
            charset += 10
        if len(re.findall(r"[a-z]",text)) >= 1:
            charset += 26
            
        entropy = round(length*math.log2(charset),2)
        self.entropy_label.configure(text=f"Entropy:{entropy} " )
    
    def calculate_brutefore(self,text):
        char_set = 0
        length = len(text)
        if re.search(r"[a-z]", text):
            char_set += 26
        if re.search(r"[A-Z]", text):
            char_set += 26
        if re.search(r"\d",text):
            char_set += 10
        if re.search(r"[!@#$%^&*(),.?\":{}|<>/;'+]",text):
            char_set += 32
                    
        G = 10**9
        time = int(char_set**length/G)
        minutes = time/60
        self.bruteforce_label.configure(text=f"Time to Crack: {minutes} minutes")
        
    def calculate_strength(self,text):
        char_set=0
        length = len(text)
        
        if re.search(r"[a-z]", text):
            char_set += 26
        if re.search(r"[A-Z]", text):
            char_set += 26
        if re.search(r"\d",text):
            char_set += 10
        if re.search(r"[!@#$%^&*(),.?\":{}|<>/;'+]",text):
            char_set += 32
        
        # Calculate Entropy
        if char_set > 0:
            entropy = length * math.log2(char_set)
        else:
            entropy = 0
        
        # Rule-Base Score
        score = 0
        if length >= 8:
            score += 1
        if length >= 12:
            score += 1
        if re.search(r"[a-z]", text):
            score += 1
        if re.search(r"[A-Z]", text):
            score += 1
        if re.search(r"\d", text):
            score += 1
        if re.search(r"[!@#$%^&*(),.?\":{}|<>/;'+]", text):
            score += 1
            
        # Pattern Penalties
        if re.fullmatch(r"(.)\1*", text):
            score -= 2
            entropy = 0
        
        #
        
        if entropy < 28 and score <= 1:
            self.strength_label.configure(text="Password Strength:  Very Weak" ,font=("Calibri",27),text_color="red")
        elif entropy < 36 or score <= 2:
            self.strength_label.configure(text="Password Strenght:  Weak", font=("Calibri",27),text_color="orange")
        elif entropy < 60 and score <= 4:
            self.strength_label.configure(text="Password Strenght:  Moderate", font=("Calibri",27),text_color="yellow")
        elif entropy < 128 and score <= 5:
            self.strength_label.configure(text="Password Strength:  Strong", font=("Calibri",27),text_color="green")
        else:
            self.strength_label.configure(text="Password Strenght:  Very Strong", font=("Calibri",27), text_color="blue")
            
            
    def run_all(self):
        text = self.pass_entry.get()
        self.characters_check(text) 
        self.uppercase_check(text)
        self.numbers_check(text)
        self.special_char_check(text)
        self.calculate_entropy(text)
        self.calculate_strength(text)
        self.calculate_brutefore(text)
        
    def toggle_password(self):
        if self.show_password:
            
            self.pass_entry.configure(show="*")
            self.shw_hid_btn.configure(text="Show")
            self.show_password = False
        else:
            self.pass_entry.configure(show="")
            self.shw_hid_btn.configure(text="Hide")
            self.show_password = True
    
app = Application()
app.mainloop()
