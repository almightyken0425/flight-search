from pprint import pprint

from pandas import DataFrame
import requests
import time
from date_generator import date_to_api_str, get_date_list, date_to_weekday, date_to_df_str, df_str_to_date
from datetime import date, timedelta


class FlightSearch:
    """
    min_duration and max_duration, start date does count
    eg.
    trip = 21th Mar to 23rd Mar
    duration = 3
    """
    def __init__(self,
                 search_start_date: date,
                 search_end_date: date,
                 min_duration: int,
                 max_duration: int
                 ):
        self.apikey = "p8h1OYbp3NG3BAfxSWk7P8OrUug8SnMf"
        self.flight_search_server = "https://api.tequila.kiwi.com/v2"
        self.flight_search_API_path = "/search"
        self.flight_search_end_point = f"{self.flight_search_server}{self.flight_search_API_path}"
        self.search_start_date = search_start_date
        self.search_end_date = search_end_date
        self.min_duration = min_duration
        self.max_duration = max_duration

    def search_flight(self, fly_from: str, fly_to: str, date_from: date, date_to: date):
        flight_search_params = {
            "fly_from": fly_from,
            "fly_to": fly_to,
            "date_from": date_to_api_str(date_from),
            "date_to": date_to_api_str(date_from),
            "return_from": date_to_api_str(date_to),
            "return_to": date_to_api_str(date_to),
            "flight_type": "round",
            "adults": 1,
            # "selected_cabins": "economy",
            # "adult_hold_bag": "1,1",
            # "adult_hand_bag": "1,1",
            "max_stopovers": 0,
            "curr": "TWD",
            "sort": "price",
            "limit": 10
        }
        flight_search_headers = {
            "apikey": self.apikey,
        }

        try:
            flight_search_response = requests.get(
                url=self.flight_search_end_point,
                params=flight_search_params,
                headers=flight_search_headers
            )
            flight_search_response.raise_for_status()
            time.sleep(2)
        except requests.exceptions.HTTPError:
            return None
        else:
            return flight_search_response.json()

    def search_direct_flight_price(self,
                                   depart_airport: str,
                                   return_airport: str,
                                   route_name: str = 'route1'
                                   ) -> DataFrame:
        route = []
        price_list = []
        depart_date_list = []
        return_date_list = []
        depart_weekday_list = []
        return_weekday_list = []
        total_price_count = ((self.search_end_date - self.search_start_date).days + 1) * \
                            (self.max_duration - self.min_duration + 1)
        print(total_price_count)
        count = 1

        depart_dates = get_date_list(start_date=self.search_start_date,
                                     end_date=self.search_end_date,
                                     date_delta=1)

        for depart_date in depart_dates:
            return_start_date = depart_date + timedelta(days=(self.min_duration - 1))
            return_end_date = depart_date + timedelta(days=(self.max_duration - 1))
            return_dates = get_date_list(start_date=return_start_date,
                                         end_date=return_end_date,
                                         date_delta=1)
            for return_date in return_dates:
                flight = self.search_flight(fly_from=depart_airport,
                                            fly_to=return_airport,
                                            date_from=depart_date,
                                            date_to=return_date)
                if flight is not None:
                    if len(flight["data"]) != 0:
                        price = flight["data"][0]["conversion"]["TWD"]
                    else:
                        price = 0
                else:
                    price = 0
                print(count)
                count += 1
                route.append(f'{depart_airport} -> {return_airport}')
                price_list.append(price)
                depart_date_list.append(date_to_df_str(depart_date))
                depart_weekday_list.append(date_to_weekday(depart_date))
                return_date_list.append(date_to_df_str(return_date))
                return_weekday_list.append(date_to_weekday(return_date))

        flight_dict = {
            f'{route_name}': route,
            f'{depart_airport}de_date': depart_date_list,
            f'{depart_airport}de_day': depart_weekday_list,
            f'{return_airport}re_date': return_date_list,
            f'{return_airport}re_day': return_weekday_list,
            f'{route_name}price': price_list
        }

        flight_dataframe = DataFrame(flight_dict, index=None)

        return flight_dataframe

    def search_transfer_flight_price(self,
                                     depart_airport: str,
                                     transfer_airport: str,
                                     return_airport: str,
                                     route1_name: str = 'route1',
                                     route2_name: str = 'route2',):
        route1 = self.search_direct_flight_price(route_name=route1_name,
                                                 depart_airport=depart_airport,
                                                 return_airport=transfer_airport,
                                                 )
        route2 = self.search_direct_flight_price(route_name=route2_name,
                                                 depart_airport=transfer_airport,
                                                 return_airport=return_airport, )

        return self.merge_flight_info(df1=route1, df2=route2)

    def merge_flight_info(self, df1: DataFrame, df2: DataFrame):
        flight_list = []
        for count1 in range(0, len(df1)):

            dict1 = {
                df1.columns[0]: df1.iloc[count1][0],
                df1.columns[1]: df1.iloc[count1][1],
                df1.columns[2]: df1.iloc[count1][2],
                df1.columns[3]: df1.iloc[count1][3],
                df1.columns[4]: df1.iloc[count1][4],
                df1.columns[5]: df1.iloc[count1][5]
            }

            for count2 in range(0, len(df2)):

                dict2 = {
                    df2.columns[0]: df2.iloc[count2][0],
                    df2.columns[1]: df2.iloc[count2][1],
                    df2.columns[2]: df2.iloc[count2][2],
                    df2.columns[3]: df2.iloc[count2][3],
                    df2.columns[4]: df2.iloc[count2][4],
                    df2.columns[5]: df2.iloc[count2][5]
                }

                if df_str_to_date(dict1[df1.columns[1]]) <= df_str_to_date(dict2[df2.columns[1]]) and df_str_to_date(dict1[df1.columns[3]]) >= df_str_to_date(dict2[df2.columns[3]]):
                    dict3 = {}
                    dict3.update(dict1)
                    dict3.update(dict2)
                    flight_list.append(dict3)
                else:
                    pass

        flight_dataframe = DataFrame(flight_list)
        print(flight_dataframe)
        return flight_dataframe
