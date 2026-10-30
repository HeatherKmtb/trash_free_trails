#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 29 14:21:21 2026

@author: heatherfriendship
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
    
def create_overview_with_lite(filein, litein, folderin, folderout):
    survey = pd.read_csv(filein)
    lite = pd.read_csv(litein)
    lite_dt = pd.read_csv(folderin + 'other_averages_calc.csv',
                          index_col=0).iloc[:, 0]
    lite_dict = lite_dt.to_dict() 
    
    all_items = ['Value Full Dog Poo Bags',
    'Value Unused Dog Poo Bags','Value Other Pet Related Stuff',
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
    survey[all_items] = survey[all_items].apply(pd.to_numeric, errors='coerce').fillna(0).astype(int)
    
    years = sorted(survey['year'].unique())
    
    records = []
    
    for year in years:
        df = survey[survey['year'] == year]
        lt = lite[lite['year'] == year]

        survey_items = df[all_items].sum().sum()
        lt_items = lt['TotItems'].sum()
        total_reported_items = survey_items + lt_items
        ssubmissions = len(df)
        lsubmissions = len(lt)
        submissions = ssubmissions + lsubmissions
        s_km = df['Distance_km'].sum()
        l_km = ssubmissions * lite_dict['Distance_km']
        km = s_km + l_km
        
        s_people = df['People'].sum()
        lite_people = lsubmissions * lite_dict['People']
        people = s_people + lite_people
        
        records.append({
            'year':int(year),
            'volunteers': people,
            'submissions':submissions,
            })
        
    results = pd.DataFrame(records).set_index('year')

    bg_color = '#312e30'
    fig, ax = plt.subplots(figsize=(9, 5), facecolor = bg_color)
    ax.set_facecolor(bg_color)
    
    afont = {'family' : 'sans-serif',
        'weight' : 'normal',
        'size'   : 8,
        'color'  : '#FFFFFF'
        }
    
    tfont = {'family' : 'sans-serif',
        'weight' : 'bold',
        'size'   : 12,
        'color'  : '#FFFFFF'
        }
    
    colors = ['#3D6A2C','#599B40']
    labels = ['volunteers','submissions']
    
    for col, c in zip(labels, colors):
        ax.plot(results.index, results[col], marker='o', color=c, label=col)
        
    ax.tick_params(colors='white', which='both')
    for spine in ax.spines.values():
        spine.set_color('white')

    ax.set_xlabel('Year', **afont)
    ax.set_ylabel('Variable', **afont)
    ax.set_title('Overview of data', **tfont)
    ax.set_xticks(results.index)
    ax.legend(facecolor=bg_color, edgecolor='white', labelcolor='white')
    ax.grid(True, alpha=0.3)
    fig.tight_layout()

    fig.savefig(f'{folderout}/overview_with_lite.png', dpi=300)
    plt.show()
    
def create_tot_items_with_lite(filein, litein, folderin, folderout):    
    survey = pd.read_csv(filein)
    lite = pd.read_csv(litein)
    lite_dt = pd.read_csv(folderin + 'other_averages_calc.csv',
                          index_col=0).iloc[:, 0]
    lite_dict = lite_dt.to_dict() 
    
    all_items = ['Value Full Dog Poo Bags',
    'Value Unused Dog Poo Bags','Value Other Pet Related Stuff',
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
    survey[all_items] = survey[all_items].apply(pd.to_numeric, errors='coerce').fillna(0).astype(int)
    
    years = sorted(survey['year'].unique())
    
    records = []
    
    for year in years:
        df = survey[survey['year'] == year]
        lt = lite[lite['year'] == year]

        survey_items = df[all_items].sum().sum()
        lt_items = lt['TotItems'].sum()
        total_reported_items = survey_items + lt_items
        ssubmissions = len(df)
        lsubmissions = len(lt)
        submissions = ssubmissions + lsubmissions
        s_km = df['Distance_km'].sum()
        l_km = ssubmissions * lite_dict['Distance_km']
        km = s_km + l_km
        
        s_people = df['People'].sum()
        lite_people = lsubmissions * lite_dict['People']
        people = s_people + lite_people
        
        records.append({
            'year':int(year),
            'total items': total_reported_items
            })
        
    results = pd.DataFrame(records).set_index('year')

    bg_color = '#312e30'
    fig, ax = plt.subplots(figsize=(9, 5), facecolor = bg_color)
    ax.set_facecolor(bg_color)
    
    afont = {'family' : 'sans-serif',
        'weight' : 'normal',
        'size'   : 8,
        'color'  : '#FFFFFF'
        }
    
    tfont = {'family' : 'sans-serif',
        'weight' : 'bold',
        'size'   : 12,
        'color'  : '#FFFFFF'
        }
    
    colors = ['#3D6A2C']
    labels = ['total items']
    
    for col, c in zip(labels, colors):
        ax.plot(results.index, results[col], marker='o', color=c, label=col)
        
    ax.tick_params(colors='white', which='both')
    for spine in ax.spines.values():
        spine.set_color('white')

    ax.set_xlabel('Year', **afont)
    ax.set_ylabel('Total Items', **afont)
    ax.set_title('Items removed from Forestry England sites', **tfont)
    ax.set_xticks(results.index)
    ax.legend(facecolor=bg_color, edgecolor='white', labelcolor='white')
    ax.grid(True, alpha=0.3)
    fig.tight_layout()

    fig.savefig(f'{folderout}/total itmes_with_lite.png', dpi=300)
    plt.show()

