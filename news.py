import requests
import io
import webbrowser
from tkinter import *
from urllib.request import urlopen
from PIL import Image, ImageTk

class NewsApp:
    def __init__(self):
        #fetch data from news api
        self.data = requests.get('https://newsapi.org/v2/top-headlines?country=us&apiKey=af5b719f0c454e8bb485fbf95e9ecf00').json()

        #initial GUI load
        self.load_gui()
        

        #load the 1st news item
        self.load_news_item(1)

    def load_gui(self):
        self.root = Tk()
        self.root.geometry("350x600")
        self.root.title('News App')
        self.root.resizable(0, 0)
        self.root.configure(background='black')

    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()

    def load_news_item(self, index):
        #clear the screen for news
        self.clear()

        # image
        try:
            img_url = self.data['articles'][index]['urlToImage']
            raw_data = urlopen(img_url).read()
            im = Image.open(io.BytesIO(raw_data)).resize((350, 250))
            photo = ImageTk.PhotoImage(im)

        except:
            img_url = 'https://www.shutterstock.com/image-vector/image-not-found-grayscale-photo-260nw-1737334631.jpg'
            raw_data = urlopen(img_url).read()
            im = Image.open(io.BytesIO(raw_data)).resize((350, 250))
            photo = ImageTk.PhotoImage(im)

        img_label = Label(self.root, image=photo)
        img_label.pack(pady=(0, 20))

        heading = Label(self.root, text=self.data['articles'][index]['title'], bg='black', fg='white', wraplength=300, justify='center')
        heading.pack(pady=(10,5))
        heading.config(font=("verdana", 15))

        details = Label(self.root, text=self.data['articles'][index]['description'], bg='black', fg='white', wraplength=300, justify='center')
        details.pack(pady=(0, 20))
        details.config(font=("verdana", 12))

        frame = Frame(self.root, bg='black')
        frame.pack(expand=True, fill=BOTH)

        if index != 0:
            prev = Button(frame, text="Prev", height=3, command= lambda :self.load_news_item(index-1))
            prev.pack(side=LEFT, expand=True, fill=X, padx=5)

        read = Button(frame, text="Read More", height=3, command= lambda :self.open_link(self.data['articles'][index]['url']))
        read.pack(side=LEFT, expand=True, fill=X, padx=5)

        if index != len(self.data['articles'])-1:
            next = Button(frame, text="Next", height=3, command= lambda :self.load_news_item(index+1))
            next.pack(side=LEFT, expand=True, fill=X, padx=5)

        self.root.mainloop()

    def open_link(self, url):
        webbrowser.open(url)

obj = NewsApp()