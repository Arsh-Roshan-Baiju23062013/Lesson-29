class India():
    def capital(self):
        print("New Delhi is the capital of India.")
    def language(self):
        print("Hindii is the most widely spoken language of India")
    def type(self):
        print("India is a developing country")
class USA():
    def capital(self):
        print("Washington, D.C, is the capital of the USA.")
    def language(self):
        print("English is the primary language of USA")
    def type(self):
        print("USA is a developed country.")
object_india=India()
object_usa=USA()

for country in (object_india,object_usa):
    country.capital()
    country.language()
    country.type()