from tkinter import *
from tkinter import messagebox

from mydb import Database
from myapi import API


class NLPApp:

    def __init__(self):
        self.dbo = Database()
        self.apio = API()

        self.root = Tk()
        self.root.title("NLPApp ")
        self.root.geometry("350x600")
        self.root.configure(bg ='#161c26')
        self.login_gui()

        self.root.mainloop()

    def login_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg ='#161c26', fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('Arial', 24,'bold'))

        #for email
        label1 = Label(self.root, text='Email')
        label1.pack(pady=(10,10))
        self.email_input = Entry(self.root,width=50 )
        self.email_input.pack(pady=(10,10),ipady=4)

        #for password
        label2 = Label(self.root, text='Password')
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=50,show='*')
        self.password_input.pack(pady=(10, 10),ipady=4)

        #for login button
        login_bt= Button(self.root,text= 'Login', width=10, height=1, command = self.perform_login)
        login_bt.pack(pady=(20,10))

        #for not login
        label3 = Label(self.root,text='Not a Member?',bg='#161c26' ,fg='white')

        label3.pack(pady=(10,10))

        #for register
        redirect_bt = Button(self.root,text='Register Now',command = self.register_gui)
        redirect_bt.pack(pady=(5,10))



    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()

    def register_gui(self):
        self.clear()
        heading = Label(self.root, text="NLPApp", bg='#161c26', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('Arial', 24, 'bold'))

        #name
        label4 = Label(self.root, text='Enter Name')
        label4.pack(pady=(10, 10))
        self.name_input = Entry(self.root, width=50)
        self.name_input.pack(pady=(10, 10), ipady=4)

        # Email
        label1 = Label(self.root, text='Enter Email')
        label1.pack(pady=(10, 10))
        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(10, 10), ipady=4)

        #for password
        label2 = Label(self.root, text='Enter Password')
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=50,show='*')
        self.password_input.pack(pady=(10, 10),ipady=4)

        #register
        register_bt = Button(self.root, text='Register Now', command=self.perform_registration)
        register_bt.pack(pady=(10, 10))

        #redirect to login page:
        label3 = Label(self.root, text='already registered', bg='#161c26', fg='white')
        label3.pack(pady=(10, 10))

        redirect_bt = Button(self.root, text = 'login now',command = self.login_gui)
        redirect_bt.pack(pady=(10, 10))


    def perform_registration(self):

        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()

        res_add= self.dbo.add_data(name, email, password)

        if res_add:
            messagebox.showinfo("Success", "Successfully Registered, You can login Now")

        else:
            messagebox.showerror("Error", "Email already exists")


    def perform_login(self):
        email = self.email_input.get()
        password = self.password_input.get()
        res_add = self.dbo.search(email, password)


        if res_add:
            messagebox.showinfo("Success", "login successfully")
            self.analysis_home()
        else:
            messagebox.showinfo('Error', 'incorrect Email/Password')

    def analysis_home(self):
        self.clear()
        heading = Label(self.root, text="NLPApp", bg='#161c26', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('Arial', 24, 'bold'))

        #sentiment
        sentiment_bt = Button(self.root,text='Sentiment Analysis',width=30,height=4, command=self.sentiment_gui)
        sentiment_bt.pack(pady=(10, 10))

        #NER
        ner_bt = Button(self.root,text='Name entry recognition',width=30,height=4, command=self.ner_gui)
        ner_bt.pack(pady=(10, 10))
        #Emotion
        emotion_bt = Button(self.root,text='Emotion Prediction',width=30,height=4, command=self.emotion_gui)
        emotion_bt.pack(pady=(10, 10))

        #Logout
        logout_bt = Button(self.root,text='logout',width=30,height=4,command =self.login_gui)
        logout_bt.pack(pady=(10, 10))


    def sentiment_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg='#161c26', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('Arial', 24, 'bold'))

        heading1 = Label(self.root, text="Sentiment Analysis", bg='#161c26', fg='white')
        heading1.pack(pady=(10, 20))
        heading1.configure(font=('Arial', 20))

        label10 =Label(self.root,text='Enter The text')
        label10.pack(pady=(10, 10))

        self.sentiment_input = Entry(self.root,width=50)
        self.sentiment_input.pack(pady=(10, 10), ipady=4)

        sentiment_bt= Button(self.root,text='Analyze Sentiment', command=self.do_sentiment_analysis)
        sentiment_bt.pack(pady=(10, 10))

        self.sentiment_result = Label(self.root,text='',bg='#161c26', fg='white')
        self.sentiment_result.pack(pady=(10, 10))
        self.sentiment_result.configure(font=('Arial', 16))

        goback_bt = Button(self.root,text='Go Back',command = self.analysis_home)
        goback_bt.pack(pady=(10, 10))

    def do_sentiment_analysis(self):

        text = self.sentiment_input.get()
        result = self.apio.sentiment_analysis(text)

        txt = ''
        for i in result:
            txt = txt + i + ' -> ' + str(result[i]) + '\n'

        print(txt)
        self.sentiment_result['text'] = txt

    def ner_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg='#161c26', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('Arial', 24, 'bold'))

        heading20 = Label(self.root, text="Named Entity Recognition", bg='#161c26', fg='white')
        heading20.pack(pady=(10, 20))
        heading20.configure(font=('Arial', 20))
        
        label10 =Label(self.root,text='Enter The text')
        label10.pack(pady=(10, 10))
        
        self.ner_input = Entry(self.root,width=50)
        self.ner_input.pack(pady=(10, 10), ipady=4)
        
        ner_bt= Button(self.root,text='Analyze Named Entities', command=self.do_ner_analysis)
        ner_bt.pack(pady=(10, 10))
        
        self.ner_result = Label(self.root,text='',bg='#161c26', fg='white')
        self.ner_result.pack(pady=(10, 10))
        self.ner_result.configure(font=('Arial', 16))
        
        goback_bt = Button(self.root,text='Go Back',command = self.analysis_home)
        goback_bt.pack(pady=(10, 10))

    def do_ner_analysis(self):
        text = self.ner_input.get()
        result = self.apio.ner(text)

        txt = ''
        for entity in result.get('entities', []):
            txt += f"{entity['name']} -> {entity['category']}\n"

        if not txt:
            txt = 'No entities found.'

        print(txt)
        self.ner_result['text'] = txt

    def emotion_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg='#161c26', fg='white')
        heading.pack(pady=(30, 30))
        heading.configure(font=('Arial', 24, 'bold'))

        heading30 = Label(self.root, text="Emotion Detection", bg='#161c26', fg='white')
        heading30.pack(pady=(10, 20))
        heading30.configure(font=('Arial', 20))
                
        label10 =Label(self.root,text='Enter The text')
        label10.pack(pady=(10, 10))
                
        self.emotion_input = Entry(self.root,width=50)
        self.emotion_input.pack(pady=(10, 10), ipady=4)
                
        emotion_bt= Button(self.root,text='Analyze Emotions', command=self.do_emotion_analysis)
        emotion_bt.pack(pady=(10, 10))
                
        self.emotion_result = Label(self.root,text='',bg='#161c26', fg='white')
        self.emotion_result.pack(pady=(10, 10))
        self.emotion_result.configure(font=('Arial', 16))
                
        goback_bt = Button(self.root,text='Go Back',command = self.analysis_home)
        goback_bt.pack(pady=(10, 10))

    def do_emotion_analysis(self):
        text = self.emotion_input.get()
        result = self.apio.emotion_prediction(text)

        if result and 'emotion' in result:
            text_result = f"Emotion -> {result['emotion']}\nConfidence -> {result['confidence']}\n"
        else:
            text_result = 'No emotions detected.'

        print(text_result)
        self.emotion_result['text'] = text_result







nlp = NLPApp()