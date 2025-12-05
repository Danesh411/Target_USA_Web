import os
import re
import html
import json
import requests
import pandas as pd
from parsel import Selector
from concurrent.futures import ThreadPoolExecutor, as_completed

final_result = []

cookies = {
    'adScriptData': 'MH',
    'sapphire': '1',
    'onboardingGuest': 'timestamp=1764312648465',
    'TealeafAkaSid': 'w6YpmSDWfUhzam1qZnjEFr9LCMhJGEdQ',
    'visitorId': '019AC93A88B20201981AF5C5C6B3A943',
    'egsSessionId': '145023b9-6927-4fee-8971-66cf6326f606',
    'hideSadReg': 'true',
    'pxcts': '9324927d-cc26-11f0-818e-36ac6726a0d7',
    '_pxvid': '93248b05-cc26-11f0-818d-aac4e7b3c4b9',
    '_fs_dwell_passed': '2d9cd993-0092-4408-942e-e7b49a16be7f',
    'login-session': '_8gRbrN1NpNs2B67bn8nO_EbWH21ucgHnra3-loJjUqGgTlbDkaKMFuQOChdhmak',
    '3YCzT93n': 'A_l3UMmaAQAArLns4IMIlSEHNx5oH3-C8x-Rky9bImtlwhXOnFWU07lzJQsqAS1yQYOucl6ZwH8AAEB3AAAAAA|1|1|26c401a635f3a0463207f6ad046ce23cbe3f48f3',
    'mystate': '1764314388935',
    'idToken': 'eyJhbGciOiJub25lIn0.eyJzdWIiOiIxMDEyMDU2MTQ1NCIsImlzcyI6Ik1JNiIsImV4cCI6MTc2NDMyODg3NiwiaWF0IjoxNzY0MzE0NDc2LCJhc3MiOiJNIiwic3V0IjoiUiIsImNsaSI6ImVjb20td2ViLTEuMC4wIiwicHJvIjp7ImZuIjoiZGFuZXNoIiwiZm51IjoiZGFuZXNoIiwiZW0iOiJkYW5lc2guc2hhcm1hLmFjdG93aXpAZ21haWwuY29tIiwicGgiOmZhbHNlLCJsZWQiOm51bGwsImx0eSI6dHJ1ZSwic3QiOiJNSCIsInNuIjpudWxsfX0.',
    'refreshToken': 'TGT.73c42e43bfe3467494f32993b9ac6b35-m',
    'accessToken': 'eyJraWQiOiJlYXMyIiwiYWxnIjoiUlMyNTYifQ.eyJzdWIiOiIxMDEyMDU2MTQ1NCIsImlzcyI6Ik1JNiIsImV4cCI6MTc2NDMyODg3NiwiaWF0IjoxNzY0MzE0NDc2LCJqdGkiOiJUR1QuNzNjNDJlNDNiZmUzNDY3NDk0ZjMyOTkzYjlhYzZiMzUtbSIsInNreSI6ImVhczIiLCJzdXQiOiJSIiwiZGlkIjoiYWFjNjBiMjJkNDdjNWJmNzM2NWZhNGRmMTg0ZjgxZTc1OTMwYjI3N2ExMDI0MDA2ZWJmOWNjMzViMGRkNWZlYiIsImVpZCI6ImRhbmVzaC5zaGFybWEuYWN0b3dpekBnbWFpbC5jb20iLCJzY28iOiJlY29tLm1lZCxvcGVuaWQiLCJjbGkiOiJlY29tLXdlYi0xLjAuMCIsInR2MSI6IjE0MzY4MCIsImFzbCI6Ik0ifQ.Yg-PhOq5qsLNSUDVsBTi9dq1bIIFP4JLFhGyFXZwhqoYaBlrQxqOUaQUGMcxsXHnrp3T6A0aTIkJ5w2bkCi87OkOcsz1_hP0iLWEYNmMgFc3UCgTistpWz_zo3U18ItBRaWo2-Ux_QfxBuVuICzor_z8nPfT_rxwBlfdaJkn-ao_-pucL8l5vgxXlc4BNkgFs7EUP3dBaVq_doA8kzIAsg-tAqfiiKwfulsnrFL4Ch40QYIRqbraZsu3I79Fs_a1zZj1jVWpzA9mRrv8dSrmXYLlaWM74W37StkvIz_t9uiLf4__FUVhHwHxZN4O75Z1TIR3c3WqEDG00H0QJB2gYg',
    'mid': '10120561454',
    'usprivacy': '1NN-',
    'stateprivacycontrols': 'N',
    'loyaltyid': 'tly.ed11ef4b7662417390091ac210726774',
    'profileCreatedDate': '2025-11-28T07:20:41.632Z',
    'sapphire_audiences': '{%22base_membership%22:true%2C%22card_membership%22:false%2C%22paid_membership%22:false}',
    'UserLocation': '13066|43.0268288|-76.0153351|NY|US',
    'fiatsCookie': 'DSI_1476|DSN_Fayetteville|DSZ_13066',
    'ci_pixmgr': 'other',
    '_gcl_au': '1.1.6849662.1764314743',
    'sddStore': 'DSI_1476|DSN_Fayetteville|DSZ_13066',
    '__gads': 'ID=d32abd057efcb65a:T=1764312650:RT=1764315108:S=ALNI_MaAUTiG_i-zKVk31ADUQG9DpO2DSQ',
    '__gpi': 'UID=000011be31439cd0:T=1764312650:RT=1764315108:S=ALNI_Mai-ZkU4-_Z6390UhcyOmSwlihhpA',
    '__eoi': 'ID=739815ab16a08dd0:T=1764312650:RT=1764315108:S=AA-AfjaFPMksqlKr_sadRPSJKfbH',
    '_tgt_session': '7851fe9a683a43e9a48142bfbcd08764.c3d0a7eabbd59d376503379310223ef597ce1c8fe9bed815b101b3efd82255e5e4f8d8e0e07a2abdf7db9a89f0a4f76ddafe3e3c7baae722bdc5d686d6614f265273ea205389bc467bd29cd1f4b84a2bb2701e71e82fbb8f121dc856d996b4dbbfcf288c235a595fec1930bb9479b46b0a7206e78d27dddb98de20e16a9a46b3fc02c438d82a8e8aedd575d836e48dee8021f559e37c325cdb5780b5ee0238c065d0ff3f6a13aacb48a1606a270d289b4e1431f3a6fba6bbe6b3ebc05fe53c48cbbbb7d2201783f093f9f378d3385f7f35cd3ded9f4beb1eb01d9daa68a5af5adb.0x6597eec060186b9350cd53a200021df95ce7c0f15fde755356767099233b067d',
    'fs_lua': '1.1764315301573',
    'fs_uid': '#o-221JN4-na1#2d3c9e29-3211-4041-acca-8f41f496f978:2d9cd993-0092-4408-942e-e7b49a16be7f:1764312651108::10#070614e6#/1795848697',
    'ffsession': '{%22sessionHash%22:%22192b8de9fa241e1764312649907%22%2C%22prevPageName%22:%22grocery:%20product%20detail%22%2C%22prevPageType%22:%22product%20details%22%2C%22prevPageUrl%22:%22https://www.target.com/p/atkins-gluten-free-keto-caramel-almond-clusters-value-pack-8ct-7-34oz/-/A-84648706#lnk=sametab%22%2C%22sessionHit%22:18%2C%22prevSearchTerm%22:%22non-search%22}',
    '_px3': '404a34affcde9a1daa3bde1d7bbc2ed936a7cc5895991f4013076ff2c67d9efa:xIixTflW3M2zytBUFh0gXVXUuRSGdeT0gYEQlsLQEqyaQpK3POYncpmAFMA7k6hZABgznCYsA61kqW9VqpAmzw==:1000:tth8GvA2s1P2RysUKIratFNQWNm8d5iarb6VtcDzy/Rt2D9UyGKN6RSyoenhIGdOaW0WpdLEX+2uiev1sBztUIQDUZknGdJtStKA701c8C3YiHXQlnWxnz4bRUh1RxVxY2kQLPlAjZFZogizd9C8YMVBBi/a1w0+++dghe5B+/nbeF+vLiEozLQSa2E+MUxY/cn07hzi9Dpz/DTMOzM7ZYogBOr5c6V/l0RuVM4u3uj/ifqLdDrcRwh7Tk2sZnnvG8GEwnnTYEtIFxlVPzk0cZSXDhMaw+eL6P+0AM5RFBcdjgnaJDAew5l6D038koTCOhQ3V8gXtNibEoqvlBjWMNhDmcA4AUz5hjgQMyIoe8qju3EfrfwZBI3M181dshjU3V6G6YlD19YefPqMn7Ja4tJTmrVFnVZzx8tSXYXPznqt1j2MImBkZNLmpRXSNYw+va0X9I71zHuXXkgocMjrXA==',
}
headers = {
    'accept': 'application/json',
    'accept-language': 'en-US,en;q=0.9',
    'origin': 'https://www.target.com',
    'priority': 'u=1, i',
    # 'referer': 'https://www.target.com/p/atkins-gluten-free-keto-caramel-almond-clusters-value-pack-8ct-7-34oz/-/A-84648706',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    # 'cookie': 'adScriptData=MH; sapphire=1; onboardingGuest=timestamp=1764312648465; TealeafAkaSid=w6YpmSDWfUhzam1qZnjEFr9LCMhJGEdQ; visitorId=019AC93A88B20201981AF5C5C6B3A943; egsSessionId=145023b9-6927-4fee-8971-66cf6326f606; hideSadReg=true; pxcts=9324927d-cc26-11f0-818e-36ac6726a0d7; _pxvid=93248b05-cc26-11f0-818d-aac4e7b3c4b9; _fs_dwell_passed=2d9cd993-0092-4408-942e-e7b49a16be7f; login-session=_8gRbrN1NpNs2B67bn8nO_EbWH21ucgHnra3-loJjUqGgTlbDkaKMFuQOChdhmak; 3YCzT93n=A_l3UMmaAQAArLns4IMIlSEHNx5oH3-C8x-Rky9bImtlwhXOnFWU07lzJQsqAS1yQYOucl6ZwH8AAEB3AAAAAA|1|1|26c401a635f3a0463207f6ad046ce23cbe3f48f3; mystate=1764314388935; idToken=eyJhbGciOiJub25lIn0.eyJzdWIiOiIxMDEyMDU2MTQ1NCIsImlzcyI6Ik1JNiIsImV4cCI6MTc2NDMyODg3NiwiaWF0IjoxNzY0MzE0NDc2LCJhc3MiOiJNIiwic3V0IjoiUiIsImNsaSI6ImVjb20td2ViLTEuMC4wIiwicHJvIjp7ImZuIjoiZGFuZXNoIiwiZm51IjoiZGFuZXNoIiwiZW0iOiJkYW5lc2guc2hhcm1hLmFjdG93aXpAZ21haWwuY29tIiwicGgiOmZhbHNlLCJsZWQiOm51bGwsImx0eSI6dHJ1ZSwic3QiOiJNSCIsInNuIjpudWxsfX0.; refreshToken=TGT.73c42e43bfe3467494f32993b9ac6b35-m; accessToken=eyJraWQiOiJlYXMyIiwiYWxnIjoiUlMyNTYifQ.eyJzdWIiOiIxMDEyMDU2MTQ1NCIsImlzcyI6Ik1JNiIsImV4cCI6MTc2NDMyODg3NiwiaWF0IjoxNzY0MzE0NDc2LCJqdGkiOiJUR1QuNzNjNDJlNDNiZmUzNDY3NDk0ZjMyOTkzYjlhYzZiMzUtbSIsInNreSI6ImVhczIiLCJzdXQiOiJSIiwiZGlkIjoiYWFjNjBiMjJkNDdjNWJmNzM2NWZhNGRmMTg0ZjgxZTc1OTMwYjI3N2ExMDI0MDA2ZWJmOWNjMzViMGRkNWZlYiIsImVpZCI6ImRhbmVzaC5zaGFybWEuYWN0b3dpekBnbWFpbC5jb20iLCJzY28iOiJlY29tLm1lZCxvcGVuaWQiLCJjbGkiOiJlY29tLXdlYi0xLjAuMCIsInR2MSI6IjE0MzY4MCIsImFzbCI6Ik0ifQ.Yg-PhOq5qsLNSUDVsBTi9dq1bIIFP4JLFhGyFXZwhqoYaBlrQxqOUaQUGMcxsXHnrp3T6A0aTIkJ5w2bkCi87OkOcsz1_hP0iLWEYNmMgFc3UCgTistpWz_zo3U18ItBRaWo2-Ux_QfxBuVuICzor_z8nPfT_rxwBlfdaJkn-ao_-pucL8l5vgxXlc4BNkgFs7EUP3dBaVq_doA8kzIAsg-tAqfiiKwfulsnrFL4Ch40QYIRqbraZsu3I79Fs_a1zZj1jVWpzA9mRrv8dSrmXYLlaWM74W37StkvIz_t9uiLf4__FUVhHwHxZN4O75Z1TIR3c3WqEDG00H0QJB2gYg; mid=10120561454; usprivacy=1NN-; stateprivacycontrols=N; loyaltyid=tly.ed11ef4b7662417390091ac210726774; profileCreatedDate=2025-11-28T07:20:41.632Z; sapphire_audiences={%22base_membership%22:true%2C%22card_membership%22:false%2C%22paid_membership%22:false}; UserLocation=13066|43.0268288|-76.0153351|NY|US; fiatsCookie=DSI_1476|DSN_Fayetteville|DSZ_13066; ci_pixmgr=other; _gcl_au=1.1.6849662.1764314743; sddStore=DSI_1476|DSN_Fayetteville|DSZ_13066; __gads=ID=d32abd057efcb65a:T=1764312650:RT=1764315108:S=ALNI_MaAUTiG_i-zKVk31ADUQG9DpO2DSQ; __gpi=UID=000011be31439cd0:T=1764312650:RT=1764315108:S=ALNI_Mai-ZkU4-_Z6390UhcyOmSwlihhpA; __eoi=ID=739815ab16a08dd0:T=1764312650:RT=1764315108:S=AA-AfjaFPMksqlKr_sadRPSJKfbH; _tgt_session=7851fe9a683a43e9a48142bfbcd08764.c3d0a7eabbd59d376503379310223ef597ce1c8fe9bed815b101b3efd82255e5e4f8d8e0e07a2abdf7db9a89f0a4f76ddafe3e3c7baae722bdc5d686d6614f265273ea205389bc467bd29cd1f4b84a2bb2701e71e82fbb8f121dc856d996b4dbbfcf288c235a595fec1930bb9479b46b0a7206e78d27dddb98de20e16a9a46b3fc02c438d82a8e8aedd575d836e48dee8021f559e37c325cdb5780b5ee0238c065d0ff3f6a13aacb48a1606a270d289b4e1431f3a6fba6bbe6b3ebc05fe53c48cbbbb7d2201783f093f9f378d3385f7f35cd3ded9f4beb1eb01d9daa68a5af5adb.0x6597eec060186b9350cd53a200021df95ce7c0f15fde755356767099233b067d; fs_lua=1.1764315301573; fs_uid=#o-221JN4-na1#2d3c9e29-3211-4041-acca-8f41f496f978:2d9cd993-0092-4408-942e-e7b49a16be7f:1764312651108::10#070614e6#/1795848697; ffsession={%22sessionHash%22:%22192b8de9fa241e1764312649907%22%2C%22prevPageName%22:%22grocery:%20product%20detail%22%2C%22prevPageType%22:%22product%20details%22%2C%22prevPageUrl%22:%22https://www.target.com/p/atkins-gluten-free-keto-caramel-almond-clusters-value-pack-8ct-7-34oz/-/A-84648706#lnk=sametab%22%2C%22sessionHit%22:18%2C%22prevSearchTerm%22:%22non-search%22}; _px3=404a34affcde9a1daa3bde1d7bbc2ed936a7cc5895991f4013076ff2c67d9efa:xIixTflW3M2zytBUFh0gXVXUuRSGdeT0gYEQlsLQEqyaQpK3POYncpmAFMA7k6hZABgznCYsA61kqW9VqpAmzw==:1000:tth8GvA2s1P2RysUKIratFNQWNm8d5iarb6VtcDzy/Rt2D9UyGKN6RSyoenhIGdOaW0WpdLEX+2uiev1sBztUIQDUZknGdJtStKA701c8C3YiHXQlnWxnz4bRUh1RxVxY2kQLPlAjZFZogizd9C8YMVBBi/a1w0+++dghe5B+/nbeF+vLiEozLQSa2E+MUxY/cn07hzi9Dpz/DTMOzM7ZYogBOr5c6V/l0RuVM4u3uj/ifqLdDrcRwh7Tk2sZnnvG8GEwnnTYEtIFxlVPzk0cZSXDhMaw+eL6P+0AM5RFBcdjgnaJDAew5l6D038koTCOhQ3V8gXtNibEoqvlBjWMNhDmcA4AUz5hjgQMyIoe8qju3EfrfwZBI3M181dshjU3V6G6YlD19YefPqMn7Ja4tJTmrVFnVZzx8tSXYXPznqt1j2MImBkZNLmpRXSNYw+va0X9I71zHuXXkgocMjrXA==',
}

df = pd.read_excel("input_sample.xlsx")

def process_row(row):
    # TODO:: URL ......
    fetch_link = row["URL"]
    zipcode = row["zipcode"]
    store_id = row["store_id"]
    key = row["key"]
    visitor_id = row["visitor_id"]


    match = re.search(r"/A-(\d+)", fetch_link)
    if match:
        tcin = match.group(1)
    else:
        print(f"TCIN not found in URL: {fetch_link}")
    if os.path.exists(rf"C:\Keval_shah\Training\target\pagesave\pdp\{tcin}.html"):
        with open(rf"C:\Keval_shah\Training\target\pagesave\pdp\{tcin}.html", "r", encoding="utf-8") as f:
            data = json.loads(f.read())
        data = data.get("data", {})
    else:

        params = {
            'key': key,
            'tcin': tcin,
            'is_bot': 'false',
            'store_id': f'{store_id}',
            'pricing_store_id': f'{store_id}',
            'has_pricing_store_id': 'true',
            'has_financing_options': 'true',
            'include_obsolete': 'true',
            'visitor_id': visitor_id,
            'skip_personalized': 'true',
            'skip_variation_hierarchy': 'true',
            'channel': 'WEB',
            'page': f'/p/A-{tcin}',
        }

        # Make the request
        response = requests.get(
            "https://redsky.target.com/redsky_aggregations/v1/web/pdp_client_v1",
            params=params,
            cookies=cookies,
            headers=headers,
        )
        # filesave(r"C:\Keval_shah\Training\target\updated_pagesave", str(tcin), response.text)
        data = response.json().get("data", {})



    ProductName = data.get("product", {}).get("item", {}).get("product_description", {}).get("title", "N/A")
    select = Selector(text=ProductName)



    #TODO:: Product Name ......
    Product_name = select.xpath("//text()").get()

    #TODO:: Description ......
    raw_description = data.get("product", {}).get("item", {}).get("product_description", {}).get("downstream_description","N/A")
    # Use Selector to parse and extract only text
    if raw_description and raw_description != "N/A":
        selector = Selector(text=f"<div>{raw_description}</div>")  # Wrap in <div>
        clean_description = selector.xpath("//text()").getall()
        clean_description = "".join(clean_description)
        clean_description = html.unescape(clean_description)  # Decode HTML entities
    else:
        clean_description = "N/A"

    #TODO:: Brand ......
    Brand = data.get("product").get("item").get("primary_brand").get("name")


    #TODO::Category / Sub - category ......
    Category = data.get("product",{}).get("item",{}).get("product_classification",{}).get("product_type_name", "N/A")
    Sub_category = data.get("product",{}).get("item",{}).get("merchandise_classification",{}).get("department_name", "N/A")

    # TODO::Product Type ......
    prouduct_type = data.get("product",{}).get("category",{}).get("name", "N/A")

    #TODO:: Regular Price ......
    Regular_Price = data.get("product", {}).get("price", {}).get("reg_retail", "N/A")

    #TODO::Sale Price ......
    Sale_Price = data.get("product", {}).get("price", {}).get("current_retail", "N/A")

    #TODO::Discount / Savings ......
    Discount_Savings  = data.get("product", {}).get("price", {}).get("save_percent", "N/A")

    #TODO:: Unit Price ......
    Unit_Price = data.get("product",{}).get("price",{}).get("formatted_unit_price", "N/A")


    #TODO:: Quantity / Pack Size ......
    split_quantity = ""
    for quantity_loop in data.get("product", {}).get("item", {}).get("product_description", {}).get("bullet_descriptions",[]):
        if "Net weight" in quantity_loop:
            split_quantity = quantity_loop.split(":</B> ")[-1].strip()
    Quantity = split_quantity if split_quantity else ""

    #TODO:: Availability ......
    Availability_check = data.get("product",{}).get("item",{}).get("cart_add_on_threshold",0)
    Availability = "In stock" if Availability_check > 1 else "Out of stock"

    #TODO:: Calories / nutrition ......
    Calories_check = ''
    nutrition_check = []
    for nutrition_loop in data.get("product",{}).get("item",{}).get("enrichment",{}).get("nutrition_facts",{}).get("value_prepared_list",[]):
        nutrition_check = nutrition_loop.get("nutrients")

        for nutriion_list1 in nutrition_loop.get("nutrients"):
            if nutriion_list1.get("name") == "Calories":
                Calories_check = nutriion_list1.get("quantity")
                break

    Calories = Calories_check if Calories_check else ""
    nutrition = nutrition_check if nutrition_check else ""


    #TODO::Ingredients ......
    ingredient = data.get("product",{}).get("item",{}).get("enrichment",{}).get("nutrition_facts",{}).get("ingredients","")

    # TODO::ProductImage ......
    ProductImage = data.get("product").get("item").get("enrichment").get("image_info").get("primary_image").get("url")

    store_params = {
        'store_id': store_id,
        'key': key,
        'visitor_id': visitor_id,
        'channel': 'WEB',
        'page': f'/p/A-{tcin}',
    }
    store_res = requests.get(
        'https://redsky.target.com/redsky_aggregations/v1/web/store_location_v1',
        params=store_params,
        cookies=cookies,
        headers=headers,
    )
    store_response = json.loads(store_res.text)
    location_name = store_response.get("data", {}).get("store",{}).get("location_name","N/A")
    address_line1 = store_response.get("data", {}).get("store",{}).get("mailing_address",{}).get("address_line1","N/A")
    postal_code = store_response.get("data", {}).get("store",{}).get("mailing_address",{}).get("postal_code","N/A")

    product_details = {
            "url":fetch_link,
            "product_name":Product_name,
            "description":clean_description,
            "brand":Brand,
            "category":Category,
            "sub_category":Sub_category,
            "product_type":prouduct_type,
            "sale_price":Sale_Price,
            "regular_price":Regular_Price,
            "discount":Discount_Savings,
            "unit_price":Unit_Price,
            "availability":Availability,
            "extract_discalimer":"N/A",
            "calories":Calories,
            "ingredients":ingredient,
            "nutritions":nutrition,
            "images":ProductImage,
            "pack_size":Quantity,
            "store_name":location_name,
            "address":address_line1,
            "zipcode":postal_code,
            "input_zipcode":zipcode,

    }


    review_dict_final = {"Url": fetch_link}
    print(f"Data saved for {fetch_link}")
    final_result.append(product_details)

if __name__ == '__main__':

    row_list = df.iterrows()
    MAX_THREADS = 5
    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = [executor.submit(process_row, row) for _, row in df.iterrows()]


if final_result:
    print(final_result)
    OUTPUT_FILE = "Target_US_web.xlsx"
    df = pd.DataFrame(final_result)
    df.to_excel(OUTPUT_FILE, index=False)
    # print(f"📁 Excel saved: {OUTPUT_FILE} with {len(final_result)} items.")
    print(f"📁 Excel saved with {len(final_result)} items.")
else:
    print("❌ No menu items found to save.")