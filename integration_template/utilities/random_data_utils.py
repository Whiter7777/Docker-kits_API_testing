import random
from string import ascii_letters, digits
from datetime import datetime, date, time


class RandomDataUtils:
    @staticmethod
    def get_random_text(word_num_min_max: tuple[int, int], words_num: int) -> str:
        random_text = ""
        for i in range(words_num):
            word = "".join(random.choice(ascii_letters + digits) for i in range(
                random.randint(word_num_min_max[0], word_num_min_max[1])))
            random_text += word+" "
        return random_text.strip()

    @staticmethod
    def get_random_data_postfix(base_name):
        postfix = datetime.now().strftime('%Y-%m-%d_%H:%M')
        return f"{base_name}_{postfix}"
