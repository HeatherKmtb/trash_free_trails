#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 08:48:52 2026

@author: heatherfriendship
"""

import pandas as pd

df = pd.read_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/monster/OverviewWC.csv')

all_items = [
    'Value Plastic Water Bottles','Value Plastic Soft Drink Bottles',
    'Value Aluminium soft drink cans',
    'Value Glass soft drink bottles','Value Milkshake bottle or carton',
    'Value Plastic energy drink bottles',
    'Value Aluminium energy drink can','Value Plastic energy gel sachet',
    'Value Plastic energy gel end',
    'Value Protein drink bottle or carton', 'Value Aluminium alcoholic drink cans',
    'Value Glass alcoholic bottles','Value Hot drinks cups',
    'Value Hot drinks tops and stirrers',
    'Value Cold drinks cups and tops','Value Cartons','Value Plastic straws',
    'Value Paper straws',
    'Value Plastic bottle, top', 'Value Glass bottle tops', 'Value Ring pull', 
    'Value Plastic bottle sleeve',
    'Value Reusable drinks container','Value Other drink related',
    'Value Confectionary/sweet wrappers','Value Wrapper "corners" / tear-offs',
    'Value Other confectionary (eg., Lollipop Sticks)',
    'Value Crisps Packets','Value Used Chewing Gum','Value Homemade lunch (eg., aluminium foil, cling film)',
    'Value BBQ related','Value Fruit peel & cores','Value Branded single-use carrier bags',
    'Value Unbranded single-use carrier bags', 'Value Branded bag for life',
    'Value Unbranded bag for life', 
    'Value Branded plastic fast / takeaway food packaging / utensils',
    'Value Unbranded plastic fast / takeaway food packaging / utensils',
    'Value Branded card or wood fast / takeaway food packaging / utensils',
    'Value Unbranded card or wood fast / takeaway food packaging / utensils',
    'Value Branded condiments packaging','Value Unbranded condiments packaging',
    'Value Branded food on the go','Value Unbranded food on the go',
    'Value Branded other food related','Value Unbranded other food related',
    'Value Clothes & Footwear','Value Textiles','Value Plastic milk bottles',
    'Value Glass milk bottles',
    'Value Plastic food containers','Value Cardboard food containers',
    'Value Cleaning products containers',
    'Value Cosmetics / deodorants', 'Value Other household',
    'Value Cigarette Butts','Value Nicotine pouches','Value Disposable vapes',
    'Value Nicotine related packaging','Value Other nicotine related',
    'Value Unbagged dog poo',
    'Value Needles / syringes','Value Other drug related','Value Broken glass or pottery',
    'Value Toilet tissue','Value Face/ baby wipes','Value Nappies','Value Period products',
    'Value Covid Masks','Value First Aid & medcal waste','Value Batteries and electronics',
    'Value Other hazardous', 'Value Camping','Value Fireworks','Value Seasonal (Christmas and/or Easter)',
    'Value Rubber balloons','Value Foil balloons','Value Outdoor event related (e.g.race)',
    'Value Biking specific','Value Hiking specific','Value Other outdoor related',
    'Value Farming','Value Forestry','Value Industrial','Value Cable ties',
    'Value Miscellaneous hard plastic','Value Miscellaneous soft plastic',
    'Value Miscellaneous card or wood','Value Miscellaneous metal',
    'Value Too small/dirty to ID','Value Other Miscellaneous']
    
    #Resolve nan issues
df[all_items] = df[all_items].apply(pd.to_numeric, errors='coerce').fillna(0).astype(int)

DRS = ['Value Plastic Water Bottles','Value Plastic Soft Drink Bottles',
'Value Aluminium soft drink cans', 'Value Glass soft drink bottles',
'Value Plastic energy drink bottles','Value Aluminium energy drink can',
'Value Aluminium alcoholic drink cans','Value Glass alcoholic bottles']

Other_drink = ['Value Milkshake bottle or carton', 'Value Plastic energy gel sachet',
'Value Plastic energy gel end','Value Protein drink bottle or carton',
'Value Hot drinks cups',
'Value Hot drinks tops and stirrers',
'Value Cold drinks cups and tops','Value Cartons','Value Plastic straws',
'Value Paper straws',
'Value Plastic bottle, top', 'Value Glass bottle tops', 'Value Ring pull', 
'Value Plastic bottle sleeve',
'Value Reusable drinks container','Value Other drink related']

Snacks = ['Value Confectionary/sweet wrappers','Value Wrapper "corners" / tear-offs',
'Value Other confectionary (eg., Lollipop Sticks)',
'Value Crisps Packets','Value Used Chewing Gum','Value Homemade lunch (eg., aluminium foil, cling film)',
'Value BBQ related','Value Fruit peel & cores','Value Branded single-use carrier bags',
'Value Unbranded single-use carrier bags', 'Value Branded bag for life',
'Value Unbranded bag for life', 
'Value Branded plastic fast / takeaway food packaging / utensils',
'Value Unbranded plastic fast / takeaway food packaging / utensils',
'Value Branded card or wood fast / takeaway food packaging / utensils',
'Value Unbranded card or wood fast / takeaway food packaging / utensils',
'Value Branded condiments packaging','Value Unbranded condiments packaging',
'Value Branded food on the go','Value Unbranded food on the go',
'Value Branded other food related','Value Unbranded other food related']

Household = ['Value Clothes & Footwear','Value Textiles','Value Plastic milk bottles',
'Value Glass milk bottles',
'Value Plastic food containers','Value Cardboard food containers',
'Value Cleaning products containers',
'Value Cosmetics / deodorants', 'Value Other household']

Nicotine = ['Value Cigarette Butts','Value Nicotine pouches','Value Disposable vapes',
'Value Nicotine related packaging','Value Other nicotine related']

Hazard = ['Value Unbagged dog poo',
'Value Needles / syringes','Value Other drug related','Value Broken glass or pottery',
'Value Toilet tissue','Value Face/ baby wipes','Value Nappies','Value Period products',
'Value Covid Masks','Value First Aid & medcal waste','Value Batteries and electronics',
'Value Other hazardous']

Outdoor = ['Value Camping','Value Fireworks','Value Seasonal (Christmas and/or Easter)',
'Value Rubber balloons','Value Foil balloons','Value Outdoor event related (e.g.race)',
'Value Biking specific','Value Hiking specific','Value Other outdoor related']

Ind = ['Value Farming','Value Forestry','Value Industrial','Value Cable ties']

Misc = ['Value Miscellaneous hard plastic','Value Miscellaneous soft plastic',
'Value Miscellaneous card or wood','Value Miscellaneous metal',
'Value Too small/dirty to ID','Value Other Miscellaneous']

df['DRS'] = df[DRS].sum(axis=1)
df['other drink related'] = df[Other_drink].sum(axis=1)
df['snacks'] = df[Snacks].sum(axis=1)
df['household'] = df[Household].sum(axis=1)
df['nicotine'] = df[Nicotine].sum(axis=1)
df['hazardous'] = df[Hazard].sum(axis=1)
df['outdoor recreation'] = df[Outdoor].sum(axis=1)
df['industrial'] = df[Ind].sum(axis=1)
df['miscellaneous'] = df[Misc].sum(axis=1)

df.to_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/monster/OverOverviewWC.csv')

