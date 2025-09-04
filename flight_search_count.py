import pandas


def get_flight_search_count():
    return int(pandas.read_csv("flight_search_count.csv")['flight_search_count'])


def update_flight_search_count(count):
    update_count_df = pandas.read_csv('flight_search_count.csv')
    update_count_df.at[0, 'flight_search_count'] = count
    update_count_df.to_csv('flight_search_count.csv', header=None)
