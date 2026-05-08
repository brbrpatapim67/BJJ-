import webbrowser
import json
import os

STUDY_FILE = "study.json"


TECHNIQUES = {
    "submission": [
        {
            "id": 1,
            "name": "Arm Triangle Choke",
            "description": "Удушающий приём, при котором рука соперника прижимается к его шее, а атакующий своим плечом с другой стороны перекрывает кровоток. Выполняется чаще всего из сайд-контроля или маунта. Важно плотно прижать голову соперника к его же руке, опустить плечо глубже под шею и сместиться в сторону для усиления давления. Цель — перекрытие сонных артерий. Основные ошибки: слабое давление плечом, неправильный угол, слишком высокое положение головы, отсутствие контроля корпуса.",
            "video": "https://youtu.be/h_OgT6NJBwM?si=zq6zpxhCZwRC4lAo"
        },
        {
            "id": 2,
            "name": "Armbar",
            "description": "Болевой приём на локтевой сустав, основанный на его переразгибании. Выполняется из гарда, маунта или при переходах. Нужно изолировать руку соперника, зажать её между бёдрами, контролировать большой палец вверх и медленно разгибать тазом. Важно плотно сжимать колени и контролировать корпус соперника. Цель — вынудить сдаться из-за боли. Основные ошибки: отсутствие контроля корпуса, разведение коленей, тяга руками вместо работы тазом, неправильное положение большого пальца.",
            "video": "https://youtu.be/fw4yqTVYZtM?si=2C3UPjXijQCNBtbd"
        },
        {
            "id": 3,
            "name": "Gogoplata",
            "description": "Редкий и сложный удушающий приём, при котором голень или стопа давит на горло соперника. Обычно выполняется из открытого или резинового гарда. Необходимо контролировать голову соперника, закинуть ногу на плечо и вытянуть её поперёк шеи. Цель — перекрытие дыхательных путей. Основные ошибки: недостаточная гибкость, плохой контроль головы, слабое давление ногой, неправильный угол атаки.",
            "video": "https://youtu.be/PsYSobSqBgI?si=iGd9LiRJNe1iPgCD"
        },
        {
            "id": 4,
            "name": "Americana",
            "description": "Болевой приём на плечевой сустав с вращением наружу. Рука соперника фиксируется на мате под углом 90 градусов, затем создаётся давление вверх и вниз. Выполняется из маунта или сайд-контроля. Важно контролировать запястье и локоть, не давая сопернику выпрямить руку. Цель — воздействие на плечевой сустав. Основные ошибки: поднимание локтя вместо вращения, слабый контроль запястья, спешка при выполнении.",
            "video": "https://youtu.be/8eS_JZh-FiA?si=hafHBfR-GMwrTXzy"
        },
        {
            "id": 5,
            "name": "Kimura",
            "description": "Болевой приём на плечо с вращением внутрь. Рука соперника фиксируется за спиной в замке. Выполняется из гарда, сайд-контроля или стоя. Важно контролировать корпус соперника и держать плотный захват кисти и запястья. Цель — давление на плечевой сустав. Основные ошибки: слабый захват, отсутствие контроля корпуса, попытка делать рывком вместо постепенного давления.",
            "video": "https://youtu.be/c5nQXCB0nro?si=U1ZwkNKZ-dB1DGmn"
        },
        {
            "id": 6,
            "name": "Heel Hook",
            "description": "Один из самых опасных болевых приёмов на ногу. Выполняется через захват пятки и вращение стопы, создающее нагрузку на колено. Используется в леглоках. Требует точного контроля бедра и колена соперника. Цель — заставить сдаться до травмы. Основные ошибки: плохой контроль ноги, вращение без фиксации, резкие движения, неправильное положение корпуса.",
            "video": "https://youtu.be/VObxX9lmYT8?si=WQE7TPvTVPsunWCc"
        },
        {
            "id": 7,
            "name": "Rear Naked Choke",
            "description": "Классический удушающий приём со спины. Рука проходит под подбородком и обхватывает шею, вторая рука фиксирует замок. Важно спрятать голову за плечо соперника и сжать локти. Цель — перекрытие кровотока. Основные ошибки: давление на подбородок вместо шеи, слабый замок, отсутствие контроля спины.",
            "video": "https://youtu.be/AdrXt2P65bw?si=DzXRFmbeK81L9oud"
        },
        {
            "id": 8,
            "name": "Guillotine",


"description": "Удушающий приём спереди при захвате шеи. Часто используется против прохода в ноги. Важно поднять локоть, закрыть пространство и контролировать корпус. Может выполняться в стойке или в гарде. Цель — сжатие шеи предплечьем. Основные ошибки: отсутствие контроля тела соперника, низкий локоть, слабое давление.",
            "video": "https://youtu.be/Cn22mnTUnk4?si=vZoYxFxsJeweQcPq"
        },
        {
            "id": 9,
            "name": "Triangle Choke",
            "description": "Удушающий приём ногами, где шея и рука соперника зажимаются между ног. Выполняется из гарда. Важно правильно зафиксировать угол, подтянуть голову и замкнуть ноги. Цель — перекрытие сонных артерий. Основные ошибки: плохой угол, незакрытый замок, отсутствие контроля головы.",
            "video": "https://youtu.be/R8_izmfZYzk?si=mWCZgPhhq6umt140"
        },
        {
            "id": 10,
            "name": "Omoplata",
            "description": "Болевой приём на плечо с использованием ног. Рука соперника фиксируется, и атакующий вращает корпус, создавая давление. Часто используется как переход к свипу. Важно контролировать корпус соперника. Основные ошибки: потеря баланса, слабый контроль руки, неправильный угол.",
            "video": "https://youtu.be/vfwMfxAKbhs?si=65w5oEEtMnOd9Oj0"
        }
    ],

    "takedown": [
        {
            "id": 11,
            "name": "Double Leg",
            "description": "Базовый тейкдаун с захватом обеих ног. Вход выполняется с уровнем ниже центра тяжести соперника. Важно держать спину прямо, толкать корпусом и завершать проход. Основные ошибки: наклон головы вниз, слабый толчок, плохой вход в ноги.",
            "video": "https://youtu.be/HVZSmAnn7Cc?si=OsGmUO6D15GY-l97"
        },
        {
            "id": 12,
            "name": "Single Leg",
            "description": "Тейкдаун с захватом одной ноги. Требует баланса и контроля. Можно завершать через подбив, скручивание или подсечку. Основные ошибки: отсутствие давления вперёд, слабый контроль ноги, неправильный баланс.",
            "video": "https://youtu.be/PdQ9CEr1xqQ?si=8IQawWMfkAHQ-1Q7"
        },
        {
            "id": 13,
            "name": "Osoto Gari",
            "description": "Мощный бросок с внешним подбивом ноги. Требует контроля верхней части тела и тайминга. Основные ошибки: слабый захват, неправильный тайминг, отсутствие баланса.",
            "video": "https://youtu.be/KeIPk8O58zs?si=sMqjIQhuOrChjWVv"
        },
        {
            "id": 14,
            "name": "Ouchi Gari",
            "description": "Внутренний подбив ноги. Выполняется с входом внутрь стойки. Важно сбить баланс назад. Основные ошибки: слабое давление корпусом, неправильный вход, потеря равновесия.",
            "video": "https://youtu.be/e-CtiY2RLwA?si=72F1kSliZqnMQyAP"
        },
        {
            "id": 15,
            "name": "Body Lock Takedown",
            "description": "Тейкдаун с обхватом корпуса. Используется контроль центра тяжести и давление. Можно завершать через бросок или проход в ноги. Основные ошибки: высокий захват, слабое давление, плохой контроль корпуса.",
            "video": "https://youtu.be/2gknwIfTeN0?si=xO1lMmsAg_vvbEcF"
        }
    ],

    "sweep": [
        {
            "id": 16,
            "name": "Scissor Sweep",
            "description": "Свип из гарда с использованием ножничного движения ног. Важно контролировать рукав/плечо и создать угол. Основные ошибки: отсутствие контроля верхней части тела, слабое движение ногами.",
            "video": "https://youtu.be/UBf7uF5x8GQ?si=AZumiScGN_9GfmLA"
        },
        {
            "id": 17,
            "name": "Butterfly Sweep",
            "description": "Свип с крюками ног. Подъём соперника происходит за счёт ног и наклона корпуса. Основные ошибки: отсутствие контроля рук, слабый подъём.",
            "video": "https://youtu.be/ysEsSEXo2zA?si=fOsrYV90BWoaoozU"
        },
        {
            "id": 18,
            "name": "Flower Sweep",
            "description": "Свип через захват руки и подъём ноги. Создаётся рычаг для переворота. Основные ошибки: слабый контроль руки, неправильный тайминг.",
            "video": "https://youtu.be/8zuFg-PigDc?si=1YaYlOegvqOIn49Z"
        },
        {
            "id": 19,
            "name": "Balloon Sweep",
            "description": "Свип с подъёмом соперника вверх ногами. Требует тайминга. Основные ошибки: неправильный момент, слабый подъём.",
            "video": "https://youtu.be/43vgBeWyJks?si=v0Yexc_yoXL6aQoG"
        },
        {
            "id": 20,
            "name": "Arm Drag Sweep",
            "description": "Свип через протягивание руки и заход за спину. Важно быстро занять позицию. Основные ошибки: медленное выполнение, слабый контроль.",
            "video": "https://youtu.be/puYwt6UIDik?si=TVeTrzTzR6NiMRET"
        },
        {
            "id": 21,
            "name": "Pendulum Sweep",
            "description": "Свип с маятниковым движением ноги. Используется инерция. Основные ошибки: слабое раскачивание, плохой контроль руки.",
            "video": "https://youtu.be/F0Qz-DcqxJw?si=4JxBqI1yd3E01qF3"
        },
        {
            "id": 22,
            "name": "Hip Bump Sweep",
            "description": "Свип с подъёмом корпуса и толчком бедром. Часто используется как переход к кимуре. Основные ошибки: отсутствие взрывного движения, плохой баланс.",
            "video": "https://youtu.be/fQDbxaK3ix8?si=7EdfUb6wfiL1lz19"
        },
        {
            "id": 23,
            "name": "X-Guard Sweep",
            "description": "Свип из X-гарда с контролем ног соперника. Используется рычаг и баланс. Основные ошибки: слабый контроль позиции, неправильный угол.",
            "video": "https://youtu.be/Q5x0Uk6Wimk?si=5YZ3n6dUBIzXVpfM"
        },
        {
            "id": 24,
            "name": "De La Riva Sweep",
            "description": "Свип из гарда Де Ла Рива с зацепом ноги. Важно контролировать баланс соперника. Основные ошибки: плохой зацеп, слабый контроль.",
            "video": "https://youtu.be/Ct5yCkAxuis?si=QWnU0xsmdNO1VImn"
        },
        {
            "id": 25,
            "name": "Tripod Sweep",
            "description": "Свип с использованием трёх точек опоры. Соперник теряет баланс назад. Основные ошибки: слабый толчок ногой, плохой контроль рукава.",
            "video": "https://youtu.be/iGhMeN3TUPM?si=uryLSJPfVpgXwZ1P"
        }
    ]
}


def save_study():
    with open(STUDY_FILE, "w", encoding="utf-8") as study_file:
        json.dump(study_items, study_file, ensure_ascii=False, indent=4)





def load_study():
    if os.path.exists(STUDY_FILE):
        with open(STUDY_FILE, "r", encoding="utf-8") as study_file:
            return json.load(study_file)
    return []

study_items = load_study()


def get_technique_by_id(technique_id):
    for category_items in TECHNIQUES.values():
        for technique in category_items:
            if str(technique["id"]) == str(technique_id):
                return technique
    return None


def get_all_techniques(category):
    return TECHNIQUES.get(category, [])


def get_category_by_id(technique_id):
    for category_name, category_items in TECHNIQUES.items():
        for technique in category_items:
            if str(technique["id"]) == str(technique_id):
                return category_name
    return None


def search_techniques(query):
    query = query.strip().lower().replace("-", " ")

    if query == "":
        return []

    found_techniques = []
    query_parts = query.split()

    for category_name, category_items in TECHNIQUES.items():
        for technique in category_items:
            technique_name = technique["name"].lower().replace("-", " ")
            name_parts = technique_name.split()
            match = False

            if len(query_parts) == 1:
                for name_part in name_parts:
                    if name_part.startswith(query_parts[0]):
                        match = True
                        break
            else:
                start_index = 0
                while start_index <= len(name_parts) - len(query_parts):
                    same = True
                    offset = 0

                    while offset < len(query_parts):
                        if not name_parts[start_index + offset].startswith(query_parts[offset]):
                            same = False
                            break
                        offset = offset + 1

                    if same:
                        match = True
                        break

                    start_index = start_index + 1

            if match:
                found_techniques.append((technique, category_name))

    return found_techniques



def add_to_study(technique_id):
    technique = get_technique_by_id(technique_id)

    if not technique:
        return "Не найдено"

    for saved_technique in study_items:
        if str(saved_technique["id"]) == str(technique_id):
            return "Уже есть"

    study_items.append(technique)
    save_study()
    return "Добавлено"



def remove_from_study(technique_id):
    for technique in study_items:
        if str(technique["id"]) == str(technique_id):
            study_items.remove(technique)
            save_study()
            return "Удалено"
    return "Не найдено"


def get_study():
    return study_items



def open_video(technique_id):
    technique = get_technique_by_id(technique_id)
    if technique:
        if technique["video"].startswith("http"):
            webbrowser.open(technique["video"])
            return "Открыто"
        else:
            return "Нет ссылки"
    return "Не найдено"
