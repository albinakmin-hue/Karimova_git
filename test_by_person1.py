## @file test.py
# @brief Программа для демонстрации класса Statistic
# @author Каримова А.М.
# @date 2026
# @varsion 1.0

class Statistic:
    "a class for calculating statistics on user behavior by date"

    """
    @brief Класс для расчета статистики по данным
    @details Содержит данные из датасета и соответствующую им дату, а также методы для работы с ними
    """
    
    def __init__(self, date, dataset):
        "constructor of the Statistic class"

        """
        @brief Конструктор класса Statistic
        @param date Дата датасета
        @param dataset Содержимое датасета
        """

        self.date = date
        self.dataset = dataset

    def get_shape(self):
        "return shape of dataset"

        """
        @brief Определение размера датасета
        @return Возвращает размер датасета
        """

        return self.dataset.shape
            

    def get_mean(self):
        "return mean of dataset"

        """
        @brief Определение среднего значения параметра датасета
        @details Датасет для данной задачи содержит 1 параметр
        @return Возвращает среднее значение
        """

        return self.dataset.mean()

    def get_median(self):
        "return median of dataset"

        """
        @brief Определение медиану значения параметра датасета
        @return Возвращает медианное значение
        """

        return self.dataset.median()

    def get_sum(self):
        "return sum of dataset"

        """
        @brief Вычисление суммы значений параметра датасета
        @return Возвращает сумму значений
        """

        return self.dataset.sum()

    def get_std(self):
        "return std of dataset"

        """
        @brief Вычисление среднего отклонения значений параметра датасета
        @return Возвращает среднее отклонение значений
        """

        return self.dataset.std()

    def get_max(self):
        "return max of dataset"

        """
        @brief Вычисление максимум из значений параметра датасета
        @return Возвращает максимум из значений
        """

        return self.dataset.max()

    def get_min(self):
        "return min of dataset"

        """
        @brief Вычисление минимум из значений параметра датасета
        @return Возвращает минимум из значений
        """

        return self.dataset.min()

    def get_describe(self):
        "return describe of dataset"

        """
        @brief Вычисление описательной статистики датасета параметра датасета
        @return Возвращает описательной статистики датасета
        """

        return self.dataset.describe()

# @brief Основная программа демонстрации работы класса Statistic
if __name__ == "__main__":
    import pandas as pd
    dataset = pd.DataFrame({'A': [11, 21, 31], 'B': [41, 51, 61]})
    stat = Statistic('2024-06-01', dataset)
    print(stat.get_shape())
    print(stat.get_mean())
    print(stat.get_median())
    print(stat.get_sum())
    print(stat.get_std())
    print(stat.get_max())
    print(stat.get_min())
    print(stat.get_describe())