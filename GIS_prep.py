#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 21 08:38:31 2026

@author: heatherfriendship
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import re
import requests

filein = '/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/classified.csv'
folderout = '/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/'


df = pd.read_csv(filein)

df['postcode'] = df['postcode'].str.upper().str.replace(' ', '', regex=False)



def classify_postcode(postcode):
    if pd.isna(postcode) or not isinstance(postcode, str):
        return 'NaN'
    
    pc = postcode.strip().upper()
    
    # UK full postcode (e.g. LL55 0AB, SW1A 1AA, CR0 2AA)
    uk_full = re.match(
        r'^([A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}|GIR ?0AA)$', pc
    )
    if uk_full:
        return 'UK'
    
    # UK outward code only (e.g. LL55, SW1A, M1)
    uk_partial = re.match(
        r'^([A-Z]{1,2}\d[A-Z\d]?|GIR0?|CR0)$', pc
    )
    if uk_partial:
        return 'UK_partial'
    
    # Irish Eircode (e.g. A65 F2E, D02 XY2)
    ie_eircode = re.match(
        r'^[A-Z]\d{2,7} ?[A-Z]{2,3}$', pc
    )
    if ie_eircode:
        return 'IE'
    
    return 'Other'

df['P_type'] = df['postcode'].apply(classify_postcode)

ons = '/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/ONSPD_FEB_2025/Data/ONSPD_FEB_2025_UK.csv'


def process_postcodes(df, ons):
    lookup = pd.read_csv(ons, low_memory=False)
    lookup['pcd'] = lookup['pcd'].str.strip().str.upper()
    
    # Separate "Other"
    df_other = df[df['P_type'] == 'Other'].copy()
    df_main = df[df['P_type'] != 'Other'].copy()
    
    df_other.to_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/other.csv')
    
    # --- UK full postcodes ---
    uk_mask = df_main['P_type'] == 'UK'
    df_uk = df_main[uk_mask].copy()
    

    df_uk['postcode_norm'] = df_uk['postcode'].str.strip().str.upper()
    df_uk = df_uk.merge(
        lookup,
        left_on='postcode_norm',
        right_on='pcd',
        how='left'
        )
    print(f"UK matches: {df_uk['oseast1m'].notna().sum()} / {len(df_uk)}")

    
    # --- UK partial postcodes ---
    uk_partial_mask = df_main['P_type'] == 'UK_partial'
    df_partial = df_main[uk_partial_mask].copy()
    

    def resolve_outward_code(postcode):
        if pd.isna(postcode):
            return None
        outward = postcode.strip().upper().split()[0]
        try:
            r = requests.get(
                f"https://api.postcodes.io/outcodes/{outward}",
                timeout=5
                )
            if r.status_code == 200:
                return r.json()['result']
        except:
            pass
        return None
        
    resolved = df_partial['postcode'].apply(resolve_outward_code)
    df_partial['lat'] = resolved.apply(lambda x: x['latitude'] if x else None)
    df_partial['lon'] = resolved.apply(lambda x: x['longitude'] if x else None)
    df_partial['oseast1m'] = resolved.apply(lambda x: x['eastings'] if x else None)
    df_partial['osnrth1m'] = resolved.apply(lambda x: x['northings'] if x else None)
        
    # Recombine
    df_result = pd.concat([df_uk, df_partial], ignore_index=True)
    
    df_result.to_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/ready.csv')

broken = df_uk[df_uk['oseast1m'].isna()]

def resolve_full_postcode(postcode):
    if pd.isna(postcode):
        return None
    pc = postcode.strip().upper()
    try:
        r = requests.get(f"https://api.postcodes.io/postcodes/{pc}", timeout=5)
        if r.status_code == 200:
            return r.json()['result']
    except:
        pass
    return None

resolved = broken['postcode'].apply(resolve_full_postcode)
broken['lat'] = resolved.apply(lambda x: x['latitude'] if x else None)
broken['lon'] = resolved.apply(lambda x: x['longitude'] if x else None)
broken['oseast1m'] = resolved.apply(lambda x: x['eastings'] if x else None)
broken['osnrth1m'] = resolved.apply(lambda x: x['northings'] if x else None)






"This is not working"



df1 = pd.read_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/ready.csv')
df2 = pd.read_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_requests/Hs data exploration/resolved.csv')

missing_mask = df1['oseast1m'].isna()

# Get the postcodes for those rows
missing_postcodes = df1.loc[missing_mask, 'postcode']

# Step 3: Find matching rows in df2 for those postcodes
df2_matches = df2[df2['postcode'].isin(missing_postcodes)]

# Step 4: Create a dictionary mapping postcode -> row data from df2
postcode_to_row = df2_matches.set_index('postcode').to_dict('index')

# Step 5: Replace the rows in df1
for idx in df1[missing_mask].index:
    postcode = df1.loc[idx, 'postcode']
    if postcode in postcode_to_row:
        # Replace the entire row with data from df2
        for col in df1.columns:
            if col in postcode_to_row[postcode]:
                df1.loc[idx, col] = postcode_to_row[postcode][col]
