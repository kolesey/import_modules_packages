def get_employees(name):
    dict_ = {
        'Иван': 500,
        'John': 200,
        'Владимир': 900
    }
    return dict_.get(name)