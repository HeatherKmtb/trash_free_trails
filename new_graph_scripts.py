#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 14:31:47 2026

@author: heatherfriendship
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def group_overarching_cats(filein, fileout):
    """
    A function which takes survey data and produces a regrouped survey file,
    with overarching categories which can then be used for producing various 
    graphs
    
    Parameters
    ----------
    
    filein: string
            path to input file of survey data
            
    fileout: string
            path for output file of regrouped data
            
    """
    
    df = pd.read_csv(filein)
    
    DRScols = ['Value Plastic Water Bottles','Value Plastic Soft Drink Bottles',
    'Value Aluminium soft drink cans', 'Value Glass soft drink bottles',
    'Value Plastic energy drink bottles','Value Aluminium energy drink can',
    'Value Aluminium alcoholic drink cans','Value Glass alcoholic bottles',
    'Value Glass soft drink bottles','Value Glass alcoholic bottles'
    ] 

    EPRcols = ['Value Milkshake bottle or carton','Value Plastic energy gel sachet',
    'Value Plastic energy gel end','Value Protein drink bottle or carton',
    'Value Hot drinks cups','Value Hot drinks tops and stirrers',
    'Value Cold drinks cups and tops','Value Cartons','Value Plastic straws',
    'Value Paper straws',
    'Value Plastic bottle, top', 'Value Glass bottle tops', 'Value Ring pull', 
    'Value Plastic bottle sleeve','Value Confectionary/sweet wrappers',
    'Value Wrapper "corners" / tear-offs','Value Other confectionary (eg., Lollipop Sticks)',
    'Value Crisps Packets','Value Branded single-use carrier bags',
    'Value Unbranded single-use carrier bags', 'Value Branded bag for life',
    'Value Unbranded bag for life', 
    'Value Branded plastic fast / takeaway food packaging / utensils',
    'Value Unbranded plastic fast / takeaway food packaging / utensils',
    'Value Branded card or wood fast / takeaway food packaging / utensils',
    'Value Unbranded card or wood fast / takeaway food packaging / utensils',
    'Value Branded condiments packaging','Value Unbranded condiments packaging',
    'Value Branded food on the go','Value Unbranded food on the go',
    'Value Plastic milk bottles','Value Glass milk bottles',
    'Value Plastic food containers','Value Cardboard food containers',
    'Value Cleaning products containers','Value Cosmetics / deodorants', 
    'Value Nicotine related packaging'
    ]
    
    poocols = ['Value Full Dog Poo Bags','Value Unused Dog Poo Bags',
           'Value Unbagged dog poo'
           ]  
    
    outdoorcols = ['Value Outdoor event related (e.g.race)',
    'Value Biking specific','Value Hiking specific','Value Other outdoor related',
    'Value Clothes & Footwear','Value Textiles'
    ]
    
    nicotinecols = ['Value Cigarette Butts','Value Nicotine pouches','Value Disposable vapes',
            'Value Nicotine related packaging','Value Other nicotine related'
            ]
    
    
    df['DRS'] = df[DRScols].sum(axis=1)
    df['pEPR'] = df[EPRcols].sum(axis=1)
    df['poo'] = df[poocols].sum(axis=1)
    df['outdoor'] = df[outdoorcols].sum(axis=1)
    df['nicotine'] = df[nicotinecols].sum(axis=1)
    
    df.to_csv(fileout, ignore_index=True)
    
    
    
    
        
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    