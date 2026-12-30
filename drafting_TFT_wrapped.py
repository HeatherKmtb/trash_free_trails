#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 09:42:03 2026

@author: heatherfriendship
"""

import pandas as pd


def overview_stats_per_year(folderin, folderout, year):
    """
    A function which takes clean yearly TFT survey data and produces monthly stats
    
    Parameters
    ----------
    
    folderin: string
             path to input folder with yearly TFT data
            
    folderout: string
           path for folder to save results in
           
    year: string
           the year in question
    """

    
    #create df for results - or could read in and append to overall stats sheet
    results = pd.DataFrame(columns = ['total_submisssions', 'total_count', 
                                      'total_survey', 'total_lite', 
                                      'total_experience','trash_watch',
                                      'no_people','distance_km','duration_hours', 
                                      'items_removed','items_surveyed', 'total_items',
                                      'total_kg','total_cokecans','Adjusted Total Items'])
    
    lite_dt = pd.read_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_per_year/other_averages_calc.csv',
                          index_col=0).iloc[:, 0]
    lite_dict = lite_dt.to_dict() 
    
    survey = pd.read_csv(folderin + 'survey/survey_' + year + '.csv')
    lite = pd.read_csv(folderin + 'lite/lite_' + year + '.csv')
    count = pd.read_csv(folderin + 'count/count_' + year + '.csv')
    CSsurvey = pd.read_csv(folderin + 'CS_survey/CS_survey_' + year + '.csv')
    CScount = pd.read_csv(folderin + 'CS_count/CS_count_' + year + '.csv')
    bag_res_lite = pd.read_csv(folderin + 'lite/bag_res_lite_' + year + '.csv')
    tfr = pd.read_csv(folderin + 'TFR/TFR_' + year + '.csv')
    experience = pd.read_csv(folderin + 'experience/experience_' + year + '.csv')
    
    dfs = [survey, CSsurvey, CScount]
    
    #total submmissions before any filtering
    count_survey = len(survey.index)    
    count_lite = len(lite.index)
    count_count = len(count.index)
    count_CSsurvey = len(CSsurvey.index)
    count_CScount = len(CScount.index)
    count_exp = len(experience.index)
    
    #Overview Stats - submitted data

    CS = [count_survey, count_lite, count_count, count_CSsurvey,
                            count_CScount]
#Total combined data sets submitted
    total_CS = sum(CS)
    cnt = [count_count, count_CScount]
#Total Count Datasets
    total_count = sum(cnt)
    srvy = [count_survey, count_CSsurvey]
#Total survey dasets
    total_survey = sum(srvy)
#Total lite datasets calculated as count_lite
    
    
    #Overview - volunteers, distance, hours, items
    mins = survey['Time_min']
    hours = []
    for m in mins:
        hour = m/60
        hours.append(hour)
        
    survey['Time_hours'] = hours    
    
    tot_people = []
    tot_time = []
    
    minutes = lite_dict['Time_min']
    time = minutes/60

    survey['Time_hours'] = survey['Time_hours'].replace(0, time).fillna(time)
    survey['People'] = survey['People'].replace(0, lite_dict['People']).fillna(lite_dict['People'])
        
    
    for df in dfs: #survey, CSsurvey & CS count
        if df.empty:
            tot_people.append(0)
            tot_time.append(0)
            continue
        people = df['People'].sum()
        hours = (df['People'] * df['Time_hours']).sum()

        tot_people.append(people)
        tot_time.append(hours)

    
    #add to total people the number of lite and count submissions
    lite_people = count_lite * lite_dict['People']
    tot_people.append(lite_people)
    count_people = count['People'].sum()
    tot_people.append(count_people)
 
#volunteers
    total_people = sum(tot_people)
    
    #removing empty rows before next steps so prevalance calc is correct
    count_df1 = count[count['TotItems'].notna()]
    count_df2 = count_df1[count_df1['Total_distance(m)'].notna()]
    CScount_df1 = CScount[CScount['TotItems'].notna()]
    CScount_df2 = CScount_df1[CScount_df1['Total_distance(m)'].notna()] 
    count = count_df2
    CScount = CScount_df2
        
    survey_km = survey['Distance_km'].sum()
    count_m = count['Total_distance(m)'].sum()
    count_km = count_m / 1000
    CScount_m = CScount['Total_distance(m)'].sum()
    CScount_km = CScount_m / 1000
    lite_km = count_lite * lite_dict['Distance_km']
    
    
    kms = [survey_km, count_km, CScount_km, lite_km]
#distance cleaned / surveyed 
    km = sum(kms)
        
    #method to estimate time spent on count
    count_time = count_count * time
    lite_time = count_lite * time
    tot_time.append(count_time)
    tot_time.append(lite_time)
#time 
    total_time = sum(tot_time) 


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
    'Value Too small/dirty to ID','Value Other Miscellaneous'
    ]
    
    all_presence = ['Full Dog Poo Bags','Unused Dog Poo Bags','Other Pet Related Stuff',
    'Plastic Water Bottles','Plastic Soft Drink Bottles','Aluminium soft drink cans',
    'Glass soft drink bottles','Milkshake bottle or carton','Plastic energy drink bottles',
    'Aluminium energy drink can','Plastic energy gel sachet','Plastic energy gel end',
    'Protein drink bottle or carton', 'Aluminium alcoholic drink cans',
    'Glass alcoholic bottles','Hot drinks cups','Hot drinks tops and stirrers',
    'Cold drinks cups and tops','Cartons','Plastic straws','Paper straws',
    'Plastic bottle, top', 'Glass bottle tops', 'Ring pull', 'Plastic bottle sleeve',
    'Reusable drinks container','Other drink related','Confectionary/sweet wrappers',
    'Wrapper "corners" / tear-offs','Other confectionary (eg., Lollipop Sticks)',
    'Crisps Packets','Used Chewing Gum','Homemade lunch (eg., aluminium foil, cling film)',
    'BBQ related','Fruit peel & cores','Branded single-use carrier bags',
    'Unbranded single-use carrier bags', 'Branded bag for life','Unbranded bag for life', 
    'Branded plastic fast / takeaway food packaging / utensils',
    'Unbranded plastic fast / takeaway food packaging / utensils',
    'Branded card or wood fast / takeaway food packaging / utensils',
    'Unbranded card or wood fast / takeaway food packaging / utensils',
    'Branded condiments packaging','Unbranded condiments packaging',
    'Branded food on the go','Unbranded food on the go','Branded other food related',
    'Unbranded other food related','Clothes & Footwear','Textiles',
    'Plastic milk bottles','Glass milk bottles','Plastic food containers',
    'Cardboard food containers','Cleaning products containers',
    'Cosmetics / deodorants', 'Other household','Cigarette Butts','Nicotine pouches',
    'Disposable vapes',
    'Nicotine related packaging','Other nicotine related','Unbagged dog poo',
    'Needles / syringes','Other drug related','broken glass or pottery',
    'Toilet tissue','Face/ baby wipes','Nappies','Period products',
    'Covid Masks','First Aid & medcal waste','batteries and electronics',
    'Other hazardous', 'Camping','Fireworks','Seasonal (Christmas and/or Easter)',
    'Rubber balloons','Foil balloons','Outdoor event related (e.g.race)',
    'Biking specific','Hiking specific','Other outdoor related',
    'Farming','Forestry','Industrial','Cable ties','Miscellaneous hard plastic',
    'Miscellaneous soft plastic','Miscellaneous card or wood','Miscellaneous metal',
    'Too small/dirty to ID','Other Miscellaneous'
    ]

    
    # Apply conversion to both DataFrames individually
    for df in [survey, CSsurvey]:
        df[all_items] = df[all_items].apply(pd.to_numeric, errors='coerce').fillna(0).astype(int)

    # Now they both have clean numeric columns
    combined = pd.concat([survey, CSsurvey], ignore_index=True)

    # Summation works the same
    reported_items = combined[all_items].sum(axis=0).to_list()
    total_reported_items = sum(reported_items)
    
    srvy_items = []
    rmv_items = [] 
    cnt_items = []
    full_srvy_items = []
        
    survey_items = survey['TotItems'].sum()   
    srvy_items.append(survey_items)
    rmv_items.append(survey_items)
    full_srvy_items.append(survey_items)
    
    CSsurvey_items = CSsurvey['TotItems'].sum()   
    srvy_items.append(CSsurvey_items)
    rmv_items.append(CSsurvey_items)
    full_srvy_items.append(CSsurvey_items)
    
    lite_items = bag_res_lite['TotItems'].sum() 
    rmv_items.append(lite_items)
    
    count_items = count['TotItems'].sum() 
    srvy_items.append(count_items)
    cnt_items.append(count_items)
    
    CScount_items = CScount['TotItems'].sum() 
    srvy_items.append(CScount_items)
    cnt_items.append(CScount_items)
    
    tfr_items = tfr['TotItems'].sum()
    srvy_items.append(tfr_items)
    rmv_items.append(tfr_items)
    
    removed_items = sum(rmv_items)
    surveyed_items = sum(srvy_items) 
    tot_count_items = sum(cnt_items)
    fully_surveyed_items = sum(full_srvy_items)
    
#total removed items (reported)
    total_items = surveyed_items + lite_items

#weight removed items
    total_kg = removed_items / 57  
#volume of removed items as number of coke cans
    total_cokecans = removed_items / 1.04
    
    new_row = pd.DataFrame([{'total_submisssions':total_CS, 'total_count':total_count,
                              'total_survey':total_survey, 'total_lite': count_lite,
                              'total_experience':count_exp,'no_people':total_people, 
                              'distance_km':km,
                              'duration_hours':total_time, 'items_removed':removed_items,
                              'items_surveyed':surveyed_items, 'total_items':total_items,
                              'total_kg':total_kg,'total_cokecans':total_cokecans,
                              }])
    
    results= pd.concat([results, new_row], ignore_index=True) 
                                        
    
    results.to_csv(folderout + '/overview_' + year + '.csv',index=False)    
    
    count = count.rename(columns={'ZMostonesAlmostHome':'MostZonesAlmostHome'})
    count = count.rename(columns={'MostZonesLunch':'MostZonesPicnic'})
    
    

    count_results = pd.DataFrame(columns = ['count_submisssions', 'count_items',
                                            'count_kms','prevalence', 'hotspots',
                                            'worst_zone'])
    
 
    distance = CScount_km + count_km

#how much is out there per km
    if distance == 0:
        prevalence = 0
    else:
        prevalence = tot_count_items/distance
    
#hot spots????
    

    mostzonesindy = ['MostZonesCarpark','MostZonesVisitorInfrastructure','MostZonesTrailMaps',
    'MostZonesTrailhead','MostZonesDogPoo','MostZonesShakedown','MostZonesTopClimb',
    'MostZonesView','MostZonesPicnic','MostZonesRoadCrossing','MostZonesSwimspot',
    'MostZonesBottomDescent','MostZonesJumps','MostZonesPause','MostZonesAlmostHome',
    'MostZonesLake','MostZonesRiver','MostZonesBeach','MostZonesSanddunes']
    
    mostzonesCS = ['MostZonesCarpark','MostZonesVisitorInfrastructure',
    'MostZonesTrailMaps','MostZonesTrailhead','MostZonesDogPoo','MostZonesShakedown',
    'MostZonesBottomDescent','MostZonesTopClimb','MostZonesView','MostZonesJumps',
    'MostZonesUplift','MostZonesPause','MostZonesPicnic','MostZonesPuncture',
    'MostZonesRoadCrossing','MostZonesAlmostHome','MostZonesSummit','MostZonesRoadCrossing',
    'MostZonesSwimspot','MostZonesCamp','MostZonesToilet','MostZonesSkiLift','MostZonesOther']

    zonecounts = []
    for z in mostzonesindy:
        df = count[count[z].notna()]
        for index,i in df.iterrows():
            zonecounts.append(z)
        
    for z in mostzonesCS:
        df = CScount[CScount[z].notna()]

        for index,i in df.iterrows():
            zonecounts.append(z)        

#mostpolluted trail zone
    if len(zonecounts) == 0:
        topzone = 'none'
    else:
        topzone = max(set(zonecounts), key=zonecounts.count)

    new_row = pd.DataFrame([{'count_submisssions':total_count, 
                'count_items':tot_count_items,
                'count_kms':distance,
                'prevalence':prevalence,
                'worst_zone':topzone}])
    count_results = pd.concat([count_results, new_row], ignore_index=True) 
 

    count_results.to_csv(folderout + '/count_' + year + '.csv',index=False)  
    
    survey_results = pd.DataFrame(columns = ['survey_submisssions', 'HQ_subs',
                'A-Team subs','CH subs', 'total items surveyed', 
                'total composition items','weight removed', 'volume removed', 'distance_kms', 'area kms2',
                'most common material', 'SUP reported','SUP calculated','most common category',
                'DRS reported','DRS total items','DRS total glass','DRS % of total items',
                'glass DRS % of DRS items','glass DRS % of total items','EPR reported',
                'EPR total items','EPR % of total items','vapes reported',
                'vapes total items','vapes % of total items','vapes % of smoking related items',
                'gel ends reported','gel ends total items','gel ends % of total items',
                'gels reported','gels total items','gels % of total items',
                'poo bags reported','poo bags total items','poo bags % of total items',
                'outdoor gear reported','outdoor gear total items',
                'outdoor gear % of total items','brand 1','brand 2',
                'brand 3'])


#Survey stats
    
#first ones currently covered in overviews except
    HQ_subs = survey['HQ'].value_counts().get('TFT HQ doing the thing', 0)
    AT_subs = survey['A-Team'].value_counts().get('I am an A-TEAMer', 0)
    CHs = survey['Community Hub'].value_counts().notna()
    CH_subs = len(CHs)
    
    kms_survey = [survey_km] 
#distance covered    
    km_survey = sum(kms_survey)
    
    plastic = ['Value Full Dog Poo Bags',
            'Value Unused Dog Poo Bags',
            'Value Plastic Water Bottles','Value Plastic Soft Drink Bottles',
            'Value Plastic bottle, top','Value Plastic energy drink bottles',
            'Value Plastic energy gel sachet','Value Plastic energy gel end', 'Value Plastic straws',
            'Value Plastic bottle sleeve',
            'Value Hot drinks tops and stirrers','Value Cold drinks cups and tops',
            'Value Branded single-use carrier bags',
            'Value Unbranded single-use carrier bags', 
            'Value Branded bag for life',
            'Value Unbranded bag for life', 
            'Value Branded plastic fast / takeaway food packaging / utensils',
            'Value Unbranded plastic fast / takeaway food packaging / utensils',
            'Value Confectionary/sweet wrappers',
            'Value Wrapper "corners" / tear-offs','Value Other confectionary (eg., Lollipop Sticks)',
            'Value Crisps Packets','Value Disposable vapes','Value Cable ties',
            'Value Face/ baby wipes',
            'Value Rubber balloons','Value Foil balloons','Value Plastic milk bottles',
            'Value Plastic food containers','Value Cleaning products containers',
            'Value Miscellaneous hard plastic','Value Miscellaneous soft plastic'
            ]
            
            
    potentially_plastic = ['Value Hot drinks cups','Value Unbranded food on the go',
                           'Value Branded food on the go','Value Branded condiments packaging',
                           'Value Unbranded condiments packaging','Value Other Pet Related Stuff',
                           'Value Farming','Value Forestry','Value Industrial',
                           'Value Milkshake bottle or carton',
                           'Value Protein drink bottle or carton','Value Nicotine related packaging'
                           ]        
            
    metal = ['Value Aluminium soft drink cans','Value Aluminium energy drink can',
             'Value Aluminium alcoholic drink cans','Value Glass bottle tops',
             'Value Ring pull','Value Cosmetics / deodorants','Value Batteries and electronics',
             'Value Miscellaneous metal'
             ]   

    glass = ['Value Glass soft drink bottles','Value Glass alcoholic bottles',
             'Value Glass milk bottles','Value Broken glass or pottery'
             ]
    
    cardboard_paper_wood = ['Value Cartons','Value Paper straws',
            'Value Branded card or wood fast / takeaway food packaging / utensils',
            'Value Unbranded card or wood fast / takeaway food packaging / utensils',
            'Value Toilet tissue','Value Cardboard food containers',
            'Value Miscellaneous card or wood'
            ]
    
    other = ['Value Reusable drinks container',
    'Value Other drink related',
    'Value Used Chewing Gum','Value Homemade lunch (eg., aluminium foil, cling film)',
    'Value BBQ related','Value Fruit peel & cores','Value Branded other food related',
    'Value Unbranded other food related','Value Clothes & Footwear',
    'Value Textiles','Value Other household',
    'Value Cigarette Butts','Value Nicotine pouches', 'Value Other nicotine related',
    'Value Unbagged dog poo','Value Needles / syringes','Value Other drug related',
    'Value Nappies', 'Value Period products','Value Covid Masks',
    'Value First Aid & medcal waste','Value Other hazardous', 'Value Camping',
    'Value Fireworks','Value Seasonal (Christmas and/or Easter)',
    'Value Outdoor event related (e.g.race)',
    'Value Biking specific','Value Hiking specific','Value Other outdoor related',
    'Value Too small/dirty to ID','Value Other Miscellaneous'
    ]
    
    plastics = combined[plastic].sum(axis=0).to_list()
    metals = combined[metal].sum(axis=0).to_list()
    glasses = combined[glass].sum(axis=0).to_list()
    papers = combined[cardboard_paper_wood].sum(axis=0).to_list()       
    potentially_plastics = combined[potentially_plastic].sum(axis=0).to_list()
    others = combined[other].sum(axis=0).to_list()     
    
    totpl = sum(plastics)
    totme = sum(metals)
    totgl = sum(glasses)
    totpa = sum(papers)    
    totppl = sum(potentially_plastics)
    tototh = sum(others)

    typedf = pd.DataFrame({'type': ['plastic','metal','glass','paper', 'potentially_plastic','other'],
                           'quantity':[totpl, totme, totgl, totpa, totppl, tototh]})

    t = typedf.loc[typedf['quantity'].idxmax()]
#Most common material    
    most_type = t['type']  

    SUP=[]
    df2 = survey[survey['Perc_SU'].notna()]
    for index,i in df2.iterrows():
        perSUP = i['Perc_SU']
        percSUP = float(perSUP)
        totitems = i['TotItems']
        result = percSUP/100 * totitems
        SUP.append(result) 

    df3 = CSsurvey[CSsurvey['Perc_SU'].notna()]
    for index,i in df3.iterrows():
        perSUP = i['Perc_SU']
        percSUP = float(perSUP)
        totitems = i['TotItems']
        result = percSUP/100 * totitems
        SUP.append(result) 

    srvy_tot = df2['TotItems'].sum()
    CSsrvy_tot = df3['TotItems'].sum()
    tot_items_surveys = srvy_tot + CSsrvy_tot
    sup = [x for x in SUP if pd.notna(x)]
    
    tot_SUP = sum(sup) 
    #calcualte percentage
#SUP proportion % reported    
    tot_percSUP = tot_SUP/tot_items_surveys *100   
    
    #check SUP percentage
    col_list_SUP = ['Value Full Dog Poo Bags','Value Unused Dog Poo Bags',
    'Value Plastic Water Bottles', 'Value Plastic Soft Drink Bottles',
    'Value Aluminium soft drink cans','Value Glass soft drink bottles',
    'Value Milkshake bottle or carton', 'Value Plastic energy drink bottles',
    'Value Aluminium energy drink can','Value Plastic energy gel sachet',
    'Value Plastic energy gel end','Value Protein drink bottle or carton', 
    'Value Aluminium alcoholic drink cans','Value Glass alcoholic bottles',
    'Value Hot drinks cups','Value Hot drinks tops and stirrers',
    'Value Cold drinks cups and tops','Value Cartons','Value Plastic straws',
    'Value Paper straws','Value Plastic bottle, top', 'Value Glass bottle tops', 
    'Value Ring pull', 'Value Plastic bottle sleeve',  
    'Value Other drink related', 'Value Confectionary/sweet wrappers',
    'Value Wrapper "corners" / tear-offs',
    'Value Other confectionary (eg., Lollipop Sticks)',
    'Value Crisps Packets', 'Value Used Chewing Gum',
    'Value BBQ related',
    'Value Branded single-use carrier bags',
    'Value Unbranded single-use carrier bags', 
    'Value Branded plastic fast / takeaway food packaging / utensils',
    'Value Unbranded plastic fast / takeaway food packaging / utensils',
    'Value Branded card or wood fast / takeaway food packaging / utensils',
    'Value Unbranded card or wood fast / takeaway food packaging / utensils',
    'Value Branded condiments packaging','Value Unbranded condiments packaging',
    'Value Branded food on the go','Value Unbranded food on the go',
    'Value Branded other food related','Value Unbranded other food related',
    'Value Plastic milk bottles',
    'Value Plastic food containers','Value Cardboard food containers',
    'Value Cigarette Butts','Value Nicotine pouches',
    'Value Disposable vapes', 'Value Nicotine related packaging',
    'Value Needles / syringes', 'Value Other drug related',
    'Value Toilet tissue','Value Face/ baby wipes',
    'Value Nappies', 'Value Period products', 'Value Covid Masks',
    'Value First Aid & medcal waste', 'Value Fireworks',
    'Value Seasonal (Christmas and/or Easter)', 'Value Rubber balloons',
    'Value Foil balloons','Value Cable ties',
    'Value Miscellaneous soft plastic',
    'Value Too small/dirty to ID',
    'Value Other Miscellaneous'
    ]
     
    calc_perc_SUP = []
    df_new = survey[all_items]
    df2 = df_new[df_new.any(axis=1)]
    for index, i in df2.iterrows():
        SUP_items = i[col_list_SUP].sum()   
        tot_items = i[all_items].sum()
        if tot_items == 0:
            continue
        calculated_SUP = (SUP_items/tot_items)*100
        calc_perc_SUP.append(calculated_SUP)
        
    df3 = CSsurvey       
    for index, i in df3.iterrows():
        SUP_items = i[col_list_SUP].sum()   
        tot_items = i[all_items].sum()
        if tot_items == 0:
            continue
        calculated_SUP = (SUP_items/tot_items)*100
        calc_perc_SUP.append(calculated_SUP)        
    SUPs = sum(calc_perc_SUP)     
#SUP proportion % calculated   
    tot_calc_SUP = SUPs/len(calc_perc_SUP)     
    
    pet_stuff = ['Value Full Dog Poo Bags','Value Unused Dog Poo Bags',
    'Value Other Pet Related Stuff'
    ]
    
    drinks_related = ['Value Plastic Water Bottles',
    'Value Plastic Soft Drink Bottles','Value Aluminium soft drink cans',
    'Value Glass soft drink bottles','Value Milkshake bottle or carton',
    'Value Plastic energy drink bottles','Value Aluminium energy drink can',
    'Value Plastic energy gel sachet','Value Plastic energy gel end',
    'Value Protein drink bottle or carton', 'Value Aluminium alcoholic drink cans',
    'Value Glass alcoholic bottles','Value Hot drinks cups',
    'Value Hot drinks tops and stirrers','Value Cold drinks cups and tops',
    'Value Cartons','Value Plastic straws','Value Paper straws',
    'Value Plastic bottle, top', 'Value Glass bottle tops', 'Value Ring pull', 
    'Value Plastic bottle sleeve','Value Reusable drinks container',
    'Value Other drink related'
    ]
    
    snack = ['Value Confectionary/sweet wrappers','Value Wrapper "corners" / tear-offs',
    'Value Other confectionary (eg., Lollipop Sticks)','Value Crisps Packets',
    'Value Used Chewing Gum','Value Homemade lunch (eg., aluminium foil, cling film)',
    'Value BBQ related','Value Fruit peel & cores','Value Branded single-use carrier bags',
    'Value Unbranded single-use carrier bags','Value Branded bag for life',
    'Value Unbranded bag for life', 
    'Value Branded plastic fast / takeaway food packaging / utensils',
    'Value Unbranded plastic fast / takeaway food packaging / utensils',
    'Value Branded card or wood fast / takeaway food packaging / utensils',
    'Value Unbranded card or wood fast / takeaway food packaging / utensils',
    'Value Branded condiments packaging','Value Unbranded condiments packaging',
    'Value Branded food on the go','Value Unbranded food on the go',
    'Value Branded other food related','Value Unbranded other food related'
    ]
    
    house = ['Value Clothes & Footwear','Value Textiles','Value Plastic milk bottles',
    'Value Glass milk bottles','Value Plastic food containers','Value Cardboard food containers',
    'Value Cleaning products containers','Value Cosmetics / deodorants', 
    'Value Other household'
    ]
    
    nicotine = ['Value Cigarette Butts','Value Nicotine pouches',
    'Value Disposable vapes','Value Nicotine related packaging',
    'Value Other nicotine related'
    ]
    
    hygiene = ['Value Unbagged dog poo','Value Needles / syringes',
    'Value Other drug related','Value Broken glass or pottery',
    'Value Toilet tissue','Value Face/ baby wipes','Value Nappies',
    'Value Period products','Value Covid Masks','Value First Aid & medcal waste',
    'Value Batteries and electronics','Value Other hazardous'
    ]
    
    recreation = ['Value Camping','Value Fireworks','Value Seasonal (Christmas and/or Easter)',
    'Value Rubber balloons','Value Foil balloons','Value Outdoor event related (e.g.race)',
    'Value Biking specific','Value Hiking specific','Value Other outdoor related'
    ]
    
    agro_ind = ['Value Farming','Value Forestry', 'Value Industrial',
    'Value Cable ties'
    ] 

    misc = ['Value Miscellaneous hard plastic','Value Miscellaneous soft plastic',
    'Value Miscellaneous card or wood','Value Miscellaneous metal',
    'Value Too small/dirty to ID','Value Other Miscellaneous'
    ]

    pets = combined[pet_stuff].sum(axis=0).to_list()
    drinks = combined[drinks_related].sum(axis=0).to_list()
    snacks = combined[snack].sum(axis=0).to_list()
    smokes = combined[nicotine].sum(axis=0).to_list()
    agros = combined[agro_ind].sum(axis=0).to_list()
    hyg = combined[hygiene].sum(axis=0).to_list()
    recre = combined[recreation].sum(axis=0).to_list()
    home = combined[house].sum(axis=0).to_list()
    miscs = combined[misc].sum(axis=0).to_list()

    totpet = sum(pets)
    totdrs = sum(drinks)
    totsn = sum(snacks)
    totsm = sum(smokes)
    totag = sum(agros)
    tothy = sum(hyg)
    totrec = sum(recre)
    totho = sum(home)
    totmis = sum(miscs)
 

    catdf = pd.DataFrame({'type': ['pet stuff','drinks','snacks','smoking', 'agro_ind',
                                   'hygiene','recreational','household','miscellaneous'],
                          'quantity':[totpet, totdrs, totsn, totsm, totag, tothy,
                                       totrec, totho, totmis]})
    
    c = catdf.loc[catdf['quantity'].idxmax()]
#Most common category of SUP    
    most_cat = c['type']  
    
    cat_results = pd.DataFrame(columns = ['category','total']) 
    
    for i in all_items:
        total = survey[i].sum()
        new_row = pd.DataFrame([{'category':i, 'total': total}])
        cat_results = pd.concat([cat_results, new_row], ignore_index=True)
        
    t = cat_results.loc[cat_results['total'].idxmax()]    
    most_ind = t['category']


type_results = pd.DataFrame(columns = ['category','total']) 

types = ['TypeMrkdTrails','TypeRoW','TypeUnofficial',
    'TypePump','TypeUrban','TypeOtherTrails','TypeAccess','TypeCar','TypeOther',]    

    
for ty in types:
    total = survey[ty].notna().sum()
    new_row = pd.DataFrame([{'category':ty, 'total': total}])
    type_results = pd.concat([type_results, new_row], ignore_index=True)

    
df = pd.read_csv('/Users/heatherfriendship/Documents/TrashFreeTrails/Data/Data_per_year/bag_averages_raw.csv')


bag_results = pd.DataFrame(columns = ['category','total']) 
    
types = ['handful', 'pocketful', 'bread bag', 'carrier bag', 'bin bag']
    
for ty in types:
    total = df[ty].notna().sum()
    new_row = pd.DataFrame([{'category':ty, 'total': total}])
    bag_results = pd.concat([bag_results, new_row], ignore_index=True)
    
filtered_survey = survey[survey['name'].notna()]  
filtered_lite = lite[lite['name'].notna()]  
filtered_count = count[count['name'].notna()] 

df_survey = pd.DataFrame({
'Date': pd.to_datetime(filtered_survey['Date_TrailClean'], format='%d/%m/%Y'),
'Community': filtered_survey['name'],
'no_people': filtered_survey['People'],
'distance_km': filtered_survey['Distance_km'],
'total_items': filtered_survey['TotItems'],
'Submission Type': 'Survey'})

# --- 2. Process Count Data ---
df_count = pd.DataFrame({
'Date': pd.to_datetime(filtered_count['Date_Count'], format='%d/%m/%Y'),
'Community': filtered_count['name'],
'no_people': filtered_count['People'],
'distance_km': filtered_count['Total_distance(m)'] / 1000, 
'total_items': filtered_count['TotItems'],
'Submission Type': 'Count'})

# --- 3. Process Lite Data ---

df_lite = pd.DataFrame({
'Date': pd.to_datetime(filtered_lite['Created Date'], format='ISO8601'),
'Community': filtered_lite['name'], # Lookup Name
'no_people': lite_dict['People'], 
'distance_km': lite_dict['Distance_km'], 
'total_items': filtered_lite['TotItems'],
'Submission Type': 'Lite'})


# Combine all three
results = pd.concat([df_survey, df_count, df_lite], ignore_index=True)

# Ensure the final order matches your requirement
results = results[['Date', 'Community', 'no_people', 'distance_km', 
                   'total_items', 'Submission Type']]

results.to_csv(folderout + 'Our_Community.csv', index=False)    

names = results['Community'].unique()

totals = pd.DataFrame(columns =['name','items'])
for n in names:
    new = results[results['Community']==n]
    items = new['total_items'].sum()
    new_row = pd.DataFrame([{'name':n,'items':items}])
    totals = pd.concat([totals, new_row], ignore_index=True)
    
totals.to_csv(folderout + 'community_totals.csv', index=False) 
    
    
        
