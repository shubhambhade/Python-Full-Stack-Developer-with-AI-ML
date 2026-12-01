class SportsNews:
    def sport_info(self):
        print("Sports information1")
        print("Sports information2")

class MovieNames:
    def movie_info(self):
        print("Movie information1")
        print("Movie information2")

class PoliticsNews:
    def politics_info(self):
        print("politics information1")
        print("politics information2")

class AbpMaza:
    def __init__(self):
        self.sport = SportsNews()
        self.movie = MovieNames()
        self.politics = PoliticsNews()

    def get_total_news(self):
        print("Welcome To ABP Maza Channel......")
        self.sport.sport_info()
        self.movie.movie_info()
        self.politics.politics_info()

abp_news = AbpMaza()
abp_news.get_total_news()