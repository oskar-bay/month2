class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"
    def earn(self):
        return "Заработал 500 донатов за 2 часа"

class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"
    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"

class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."
    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"

# персонаж в первую очередь стример, поэтому этот родительский класс стоит первым, метод live даст класс Streamer,
# потому что он стоит первым по MRO, если поменять их местами то метод будет передаваться от Mutant, изначально
# "Запускаю стрим! Подписывайтесь, ставьте лайки!", а если поменять местами то "Я... я свечусь в темноте... это мой
# вайб..." будет первым
class GlowStreamer(Streamer, Mutant):
    def ultimate_content(self):
        return f"Хочу Собрать на стриме рекордное кол-во зрителей, ведь я {self.superpower()}, также {self.earn()}\n"

# персонаж настоящий киборг, поэтому класс Мутант должен стоять первым, от него и получаем метод live, если
# поменять родителей местами то этот метод мы получим от класса Тиктокер. Первая версия Я... я свечусь в темноте...
# это мой вайб..." вторая версия "Снимаю трендовый тикток под песню месяца!"
class ViralCyborg(Mutant, TikToker):
    def ultimate_content(self):
        return f"Вместо рук у меня ракетная установка, поэтому я {self.viral()} Еще я {self.superpower()}\n"

# персонаж популярный тиктокер и живет за счет донатов, а донаты в тиктоке получить легче всего, поэтому класс Тиктокер
# первый, его метод live и получает созданный нами объект если поменять родителей местами, то этот метод мы получим от
# второго род класса - Streamer. То есть в таком порядке первая строка "Снимаю трендовый тикток под песню месяца!" при
# смене родителей местами "Запускаю стрим! Подписывайтесь, ставьте лайки!"
class DonateMage(TikToker, Streamer):
    def ultimate_content(self):
        return f"Думаю что наберу 100 000 подписчиков в ТикТоке, так как я {self.earn()}, {self.viral()}\n"


kai = GlowStreamer()
print(GlowStreamer.mro())
print(kai.live())
print(kai.ultimate_content())

speed = ViralCyborg()
print(ViralCyborg.mro())
print(speed.live())
print(speed.ultimate_content())

mellstroy = DonateMage()
print(DonateMage.mro())
print(mellstroy.live())
print (mellstroy.ultimate_content())

class CheckMixin:
    def live(self):
        return f'Проверено модерацией:\n{super().live()}'

class CheckedDonateMage(CheckMixin, DonateMage):
    pass

checked_mellstroy = CheckedDonateMage()
print(CheckedDonateMage.mro())
print(checked_mellstroy.live())
print (checked_mellstroy.ultimate_content())
