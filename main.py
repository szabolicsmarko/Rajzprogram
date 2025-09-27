import turtle
from rajz_SzM import rajzolj_csillagot_SzM, allitsd_tollat_be


class RajzProgram_SzM:
    def __init__(self, oldal_szam=5, hossz=150):
        self.oldal_szam = oldal_szam
        self.hossz = hossz

        self.screen = turtle.Screen()
        self.screen.setup(width=600, height=600)
        self.screen.title("Python Projekt: Csillag Rajzoló")
        self.screen.bgcolor("lightblue")

        self.pen = turtle.Turtle()
        self.pen.hideturtle()

        allitsd_tollat_be(self.pen, "darkgreen", 3, 0)

        self.draw()
        self.setup_events()

    def draw(self):
        self.pen.clear()

        rajzolj_csillagot_SzM(self.pen, self.hossz, 144)

    def valts_szint_kekre(self):
        self.pen.color("blue")
        self.draw()

    def valts_szint_pirosra(self):
        self.pen.color("red")
        self.draw()

    def setup_events(self):
        self.screen.listen()
        self.screen.onkey(self.valts_szint_kekre, "k")
        self.screen.onkey(self.valts_szint_pirosra, "p")

    def run(self):
        self.screen.mainloop()


if __name__ == "__main__":
    app = RajzProgram_SzM()
    app.run()