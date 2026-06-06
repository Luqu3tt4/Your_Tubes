from textual.app import App

#é a definição do app
class Downloader(App): 
    pass    

#Roda o app
if __name__ == "__main__":
    app = Downloader()
    app.run(inline=True)