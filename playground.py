import flight_search

flight_searcher = flight_search.FlightSearch()

flight_info_2 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="12/04/2023", date_to="19/04/2023")
flight_price_list_2 = []
for price in flight_info_2["data"]:
    flight_price_list_2.append(price["fare"]["adults"])

print(flight_price_list_2)

flight_info_3 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="12/04/2023", date_to="20/04/2023")
flight_price_list_3 = []
for price in flight_info_3["data"]:
    flight_price_list_3.append(price["fare"]["adults"])

print(flight_price_list_3)

flight_info_4 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="12/04/2023", date_to="21/04/2023")
flight_price_list_4 = []
for price in flight_info_4["data"]:
    flight_price_list_4.append(price["fare"]["adults"])

print(flight_price_list_4)

flight_info_5 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="12/04/2023", date_to="22/04/2023")
flight_price_list_5 = []
for price in flight_info_5["data"]:
    flight_price_list_5.append(price["fare"]["adults"])

print(flight_price_list_5)

flight_info_6 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="17/04/2023", date_to="19/04/2023")
flight_price_list_7 = []
for price in flight_info_6["data"]:
    flight_price_list_7.append(price["fare"]["adults"])

print(flight_price_list_7)

flight_info_8 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="17/04/2023", date_to="20/04/2023")
flight_price_list_8 = []
for price in flight_info_8["data"]:
    flight_price_list_8.append(price["fare"]["adults"])

print(flight_price_list_8)

flight_info_9 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="17/04/2023", date_to="21/04/2023")
flight_price_list_9 = []
for price in flight_info_9["data"]:
    flight_price_list_9.append(price["fare"]["adults"])

print(flight_price_list_9)

flight_info_10 = flight_searcher.search_flight(fly_to="LAX", fly_from="TPE", date_from="17/04/2023", date_to="22/04/2023")
flight_price_list_10 = []
for price in flight_info_10["data"]:
    flight_price_list_10.append(price["fare"]["adults"])

print(flight_price_list_10)