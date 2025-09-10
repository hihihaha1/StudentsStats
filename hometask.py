import urllib
import unittest

from collections import defaultdict
from urllib.request import urlopen
import ssl

context = ssl.create_default_context()

url = 'https://alexbers.com/python/home.html'
file_name = 'home.html'

with urllib.request.urlopen(url) as response:
    html_content = response.read()

with open(file_name, 'wb') as file:
    file.write(html_content)

with open(file_name, 'r', encoding='cp1251') as file:
    html_content = file.read()

response = urlopen(url, context=context)


def make_stat(file_name):
    html_str = str(html_content)
    people = []
    indices = []
    index = -1

    while True:
        index = html_str.find("<h3>", index+1)
        if index == -1:
            break
        indices.append(index)

    for i in range(0, len(indices)-1):
        people.append(html_str[indices[i]
                               + 4:html_str.find("</h3", indices[i])])
        html_year = html_str[indices[i]:indices[i+1]]
        for j in html_year:
            start = html_year.find("/>") + 2
            end = html_year.find("<", start)
            people.append(html_year[start:end])
            html_year = html_year[end:]
            if html_year.find("/>") == -1:
                break
    people.append(html_str[indices[len(indices)-1]
                           + 4:html_str.find("</h3", indices[len(indices)-1])])
    html_year = html_str[indices[len(indices)-1]:len(html_str)]
    for j in html_year:
        start = html_year.find("/>")+2
        end = html_year.find("<", start)
        people.append(html_year[start:end])
        html_year = html_year[end:]
        if html_year.find("/>") == -1:
            break

    general_stats = defaultdict(dict)
    for times in range(2012, 2004, -1):
        people_sliced = people[people.index(str(times))
                               + 1:people.index(str(times-1))]
        women_dict = {}
        man_dict = {}
        for student in people_sliced:
            name_surname = student.split(" ", 2)
            first_name = name_surname[1]
            if ((first_name[-1] == "а" or first_name[-1] == "я"
                 or first_name == "Любовь") and first_name != "Илья"
                    and first_name != "Лёва" and first_name != "Никита"):
                if first_name in women_dict:
                    women_dict[first_name] += 1
                else:
                    women_dict[first_name] = 1
            else:
                if first_name in man_dict:
                    man_dict[first_name] += 1
                else:
                    man_dict[first_name] = 1
        general_stats[str(times)]['Женщины'] = women_dict
        general_stats[str(times)]['Мужчины'] = man_dict

    times = times - 1
    people_sliced = people[people.index(str(times))+1:]
    women_dict = {}
    man_dict = {}
    for student in people_sliced:
        name_surname = student.split(" ", 2)
        first_name = name_surname[1]
        if ((first_name[-1] == "а" or first_name[-1] == "я"
             or first_name == "Любовь") and first_name != "Илья"
                and first_name != "Лёва" and first_name != "Никита"):
            if first_name in women_dict:
                women_dict[first_name] += 1
            else:
                women_dict[first_name] = 1
        else:
            if first_name in man_dict:
                man_dict[first_name] += 1
            else:
                man_dict[first_name] = 1
    general_stats[str(times)]['Женщины'] = women_dict
    general_stats[str(times)]['Мужчины'] = man_dict

    return general_stats
    pass


def extract_years(stat):
    return sorted(stat.keys())
    """
    Функция принимает на вход вычисленную статистику и выдаёт список годов,
    упорядоченный по возрастанию.
    """
    pass

def extract_general(stat):
    stats_general = defaultdict(int)
    for year in stat.values():
        for gender_student in year.values():
            for name, count in gender_student.items():
                stats_general[name] += count
    return sorted(stats_general.items(),
                  key=lambda item: (-item[1], item[0]))


def extract_general_male(stat):
    men_dict_stats = defaultdict(int)
    for year in stat.values():
        for man, count in year["Мужчины"].items():
            men_dict_stats[man] += count
    return sorted(men_dict_stats.items(),
                  key=lambda item: (-item[1], item[0]))
    """
    Функция принимает на вход вычисленную статистику и выдаёт список tuple'ов
    (имя, количество) общей статистики для имён мальчиков.
    Список должен быть отсортирован по убыванию количества.
    """
    pass


def extract_general_female(stat):
    women_dict_stats = defaultdict(int)
    for year in stat.values():
        for woman, count in year["Женщины"].items():
            women_dict_stats[woman] += count
    return sorted(women_dict_stats.items(),
                  key=lambda item: (-item[1], item[0]))
    """
    Функция принимает на вход вычисленную статистику и выдаёт список tuple'ов
    (имя, количество) общей статистики для имён девочек.
    Список должен быть отсортирован по убыванию количества.
    """
    pass


def extract_year(stat, year):
    spot_year = defaultdict(int)
    for student_sex in stat[year]:
        for name, count in stat[year][student_sex].items():
            spot_year[name] += count
    return sorted(spot_year.items(),
                  key=lambda item: (-item[1], item[0]))
    """
    Функция принимает на вход вычисленную статистику и год.
    Результат — список tuple'ов (имя, количество) общей статистики для всех
    имён в указанном году.
    Список должен быть отсортирован по убыванию количества.
    """
    pass


def extract_year_male(stat, year):
    return sorted(stat[year]["Мужчины"].items(),
                  key=lambda item: (-item[1], item[0]))
    """
    Функция принимает на вход вычисленную статистику и год.
    Результат — список tuple'ов (имя, количество) общей статистики для всех
    имён мальчиков в указанном году.
    Список должен быть отсортирован по убыванию количества.
    """
    pass


def extract_year_female(stat, year):
    return sorted(stat[year]["Женщины"].items(),
                  key=lambda item: (-item[1], item[0]))
    """
    Функция принимает на вход вычисленную статистику и год.
    Результат — список tuple'ов (имя, количество) общей статистики для всех
    имён девочек в указанном году.
    Список должен быть отсортирован по убыванию количества.
    """
    pass


if __name__ == '__main__':
    import test_homestat
    unittest.main(module=test_homestat)
