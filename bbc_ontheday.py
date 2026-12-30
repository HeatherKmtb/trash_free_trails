#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun 11 13:43:32 2026

@author: heatherkay
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def add_extra_data(filein, historic, fileout, items, bags):
    """
    A function which takes data from a repeated event clean and adds it to 
    historical data for that event / location with top category data. 
    Here DRS, EPR and dog poo.
    
    Parameters
    ----------
    
    filein: string
            path to input csv of new composition data
            
    loughrigg: string
            path to csv with existing regrouped historic event data
            
    fileout: string
            path for folder to save results in
           
    items: int
            number of items from counted bags
            
    bags: int
            number of bags with no count of items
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
    
    total_items = df['TotItems'].sum()

    DRS = df[DRScols].sum().sum()
    EPR = df[EPRcols].sum().sum()
    poo = df[poocols].sum().sum()
    
    perc_DRS = DRS/total_items
    perc_EPR = EPR/total_items
    perc_poo = poo/total_items
    
    extra = bags * 131.9
    
    new_items = total_items + items + extra
    new_DRS = new_items * perc_DRS
    new_EPR = new_items * perc_EPR
    new_poo = new_items * perc_poo
    
    people = df['People'].sum()
    km = df['Distance_km'].sum()
    df['Time_hours'] = df['Time_min'] / 60
    
    total_time = (df['People'] * df['Time_hours']).sum()
    date = '13/06/2026'
    
    results = pd.read_csv(historic)
    
    new_row = pd.DataFrame([{'Date_TrailClean':date, 'People':people, 'Distance_km':km,
                              'Time_hours':total_time, 'TotItems':new_items,
                              'DRS':new_DRS, 'EPR':new_EPR, 
                              'poo':new_poo
                              }])
    
    results= pd.concat([results, new_row], ignore_index=True) 
                                        
    
    results.to_csv(fileout,index=False)  

    
    
    
    

def loughrigg_stats_and_graphs(TFTin, folderout):
    """
    A function which takes prepared data and produces graphs
    
    Parameters
    ----------
    
    TFTin: string
             path to input csv of Loughrigg data
            
    folderout: string
           path for folder to save results in
    """

        
    df = pd.read_csv(TFTin)
         
    bg_color = '#312e30' 

    df_sorted = df

    fig, ax = plt.subplots(figsize=(10, 6), facecolor=bg_color)
    ax.set_facecolor(bg_color)

    ax.bar(df_sorted['Date_TrailClean'], df_sorted['TotItems'], color='#84C26C', label='Other Items')
    ax.bar(df_sorted['Date_TrailClean'], df_sorted['DRS'] + df_sorted['EPR'] + df_sorted['poo'], color='#599B40', label='dog poo')
    ax.bar(df_sorted['Date_TrailClean'], df_sorted['DRS'] + df_sorted['EPR'], color='#3D6A2C', label='pEPR Items')
    ax.bar(df_sorted['Date_TrailClean'], df_sorted['DRS'], color='#223B18', label='DRS Items')
    
    afont = {'family' : 'sans-serif',
        'weight' : 'normal',
        'size'   : 12,
        'color' : 'white'}
    
    tfont = {'family' : 'sans-serif',
        'weight' : 'bold',
        'size'   : 18,
        'color' : 'white'}
    
    for idx, row in df_sorted.iterrows():
        x = row['Date_TrailClean']
        total = row['TotItems']
        
        # Skip calculations if total is 0 to avoid DivisionByZero errors
        if total == 0:
            continue
            
        # Define the top edge of each individual section
        drs_top = row['DRS']
        epr_top = drs_top + row['EPR']
        poo_top = epr_top + row['poo']
        
        # Calculate percentages
        drs_pct = (row['DRS'] / total) * 100
        epr_pct = (row['EPR'] / total) * 100
        poo_pct = (row['poo'] / total) * 100
        
        # --- Label Placement Logic ---
        # We place the text at the midpoint of each segment: (bottom_edge + top_edge) / 2
        
        # DRS Items (Bottom segment)
        if drs_pct > 2: # Only show label if the segment is large enough to fit text
            ax.text(x, drs_top / 2, f'{drs_pct:.1f}%', ha='center', va='center', color='white', fontsize=9)
            
        # pEPR Items (Second segment)
        if epr_pct > 2:
            ax.text(x, (drs_top + epr_top) / 2, f'{epr_pct:.1f}%', ha='center', va='center', color='white', fontsize=9)
            
        # Dog Poo (Third segment)
        if poo_pct > 2:
            ax.text(x, (epr_top + poo_top) / 2, f'{poo_pct:.1f}%', ha='center', va='center', color='white', fontsize=9)


    ax.set_xlabel('Date', **afont)
    ax.set_ylabel('Total Items', **afont)
    ax.set_title('Items per Trail Clean Breakdown', **tfont, pad=15)
    ax.legend(facecolor=bg_color, edgecolor='white', labelcolor='white')

    # Rotate x-axis labels to prevent overlapping
    plt.xticks(rotation=45, ha='right')
    ax.tick_params(colors='white', which='both')
    
    for spine in ax.spines.values():
        spine.set_color('white')


    plt.savefig(folderout + '/total_items.png', bbox_inches='tight',
                facecolor = bg_color, edgecolor='none')
    plt.close
    
    #section for overview statistics
    total_items = df['TotItems'].sum()
    total_people = df['People'].sum()
    metric_subs = len(df.index)
    survey_km = df['Distance_km'].sum()
    items_km = total_items/survey_km
    metric_items_km = items_km
    metric_volunteers = total_people  
    metric_km = survey_km 
    
    df['items_km'] = df['TotItems']/df['Distance_km']
    
    
    # Setup the card styling colors
    text_muted = '#A0AEC0'      #slate gray for labels
    text_highlight = '#3D6A2C'  #Trail clean green

    # Create a 6x6 figure with a completely hidden axis grid
    fig, ax = plt.subplots(figsize=(8, 6), facecolor=bg_color)
    ax.set_facecolor(bg_color)
    ax.axis('off')

    # Main Dashboard Title
    ax.text(0.5, 0.85, f"Total Items Removed = {int(total_items):,}", color='white', 
            fontsize=26, fontweight='bold', ha='center')

    # --- TOP ROW ---
    # Top Left: Data Submissions
    ax.text(0.25, 0.72, f"{int(metric_subs):,}", color='white', 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.25, 0.62, "Data Submissions", color=text_muted, 
            fontsize=11, ha='center')

    # Top Right: Items Per KM
    ax.text(0.75, 0.72, f"{metric_items_km:.1f}", color=text_highlight, 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.75, 0.62, "Items / km Cleaned", color=text_muted, 
            fontsize=11, ha='center')

    # --- BOTTOM ROW ---
    # Bottom Left: Number of Volunteers
    ax.text(0.25, 0.37, f"{int(metric_volunteers):,}", color='white', 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.25, 0.27, "Total Volunteers", color=text_muted, 
            fontsize=11, ha='center')

    # Bottom Right: KMs Cleaned
    ax.text(0.75, 0.37, f"{metric_km:.1f}", color=text_highlight, 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.75, 0.27, "Kilometers Surveyed", color=text_muted, 
            fontsize=11, ha='center')

    # --- GRID DIVIDER LINES ---
    # Horizontal separator line
    ax.plot([0.1, 0.9], [0.5, 0.5], color='#4A5568', lw=1, alpha=0.5)
    # Vertical separator line
    ax.plot([0.5, 0.5], [0.2, 0.8], color='#4A5568', lw=1, alpha=0.5)

    # Save the modern KPI block out as an image card
    plt.tight_layout()
    plt.savefig(folderout + '/summary_kpi_card.png', dpi=300, bbox_inches='tight', 
                facecolor=bg_color, edgecolor='none')
    plt.close()
    

    text_color = 'white'
    
    # Normalized values (0–100%)
    totitems_norm = df['TotItems'] / df['TotItems'].max() * 100
    people_norm = df['People'] / df['People'].max() * 100
    items_km_norm = df['items_km'] / df['items_km'].max() * 100
    
    fig, ax = plt.subplots(figsize=(10, 5), facecolor=bg_color)
    ax.set_facecolor(bg_color)
    
    x = np.arange(len(df))
    width = 0.25
    
    # Plot normalized bars
    bars1 = ax.bar(x - width, totitems_norm, width, label='Total Items', color='#3D6A2C')
    bars2 = ax.bar(x, people_norm, width, label='Volunteers', color='#648856')
    bars3 = ax.bar(x + width, items_km_norm, width, label='Items / km', color='#8BA680')
    
    # Styling
    ax.grid(False)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(text_color)
    ax.spines['bottom'].set_color(text_color)
    ax.tick_params(colors=text_color)
    
    ax.set_title('Trail Clean Statistics (Normalized)', color=text_color, fontsize=18, fontweight='bold', pad=15)
    ax.set_ylabel('Normalized (%)', color=text_color)
    ax.set_xticks(x)
    ax.set_xticklabels(df['Date_TrailClean'], rotation=45, ha='right', color=text_color)
    
    # Legend
    legend = ax.legend(frameon=False, loc='upper left', bbox_to_anchor=(1,1))
    for text in legend.get_texts():
        text.set_color(text_color)
    
    # Value labels: show original numbers on top
    for bar, vals in zip([bars1, bars2, bars3],
                         [df['TotItems'], df['People'], df['items_km']]):
        for rect, val in zip(bar, vals):
            ax.text(rect.get_x() + rect.get_width()/2,
                    rect.get_height() + 2,
                    f'{int(val)}',
                    ha='center',
                    va='bottom',
                    color=text_color,
                    fontsize=9)
    
    plt.tight_layout()
    plt.savefig(folderout + '/stats.png', dpi=300, bbox_inches='tight', facecolor=bg_color)
    plt.close()
    
    
def lite_data(filein, averages, graphsout):
    """
    A function which takes lite data and produces graphs
    
    Parameters
    ----------
    
    TFTin: string
             path to input csv of Loughrigg data
             
    averages: string
            path for other_averages_calc file
            
    folderout: string
           path for folder to save results in
    """
    
    lite = pd.read_csv(filein)
    
    lite_dt = pd.read_csv(averages,
                          index_col=0).iloc[:, 0]
    lite_dict = lite_dt.to_dict()
    
    subs = len(lite.index)
    minutes = lite_dict['Time_min']
    time = minutes/60
    lite_time = subs * time
    lite_people = subs * lite_dict['People']
    lite_km = subs * lite_dict['Distance_km']
    total_items = lite['TotItems'].sum() 
    items_km = total_items / lite_km
    
    # Setup the card styling colors
    text_muted = '#A0AEC0'      #slate gray for labels
    text_highlight = '#3D6A2C'  #Trail clean green
    bg_color = '#312e30' 

    # Create a 6x6 figure with a completely hidden axis grid
    fig, ax = plt.subplots(figsize=(8, 6), facecolor=bg_color)
    ax.set_facecolor(bg_color)
    ax.axis('off')

    # Main Dashboard Title
    ax.text(0.5, 0.85, f"Total Items Removed = {int(total_items):,}", color='white', 
            fontsize=26, fontweight='bold', ha='center')

    # --- TOP ROW ---
    # Top Left: Data Submissions
    ax.text(0.25, 0.72, f"{int(subs):,}", color='white', 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.25, 0.62, "Data Submissions", color=text_muted, 
            fontsize=11, ha='center')

    # Top Right: Items Per KM
    ax.text(0.75, 0.72, f"{items_km:.1f}", color=text_highlight, 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.75, 0.62, "Items / km Cleaned", color=text_muted, 
            fontsize=11, ha='center')

    # --- BOTTOM ROW ---
    # Bottom Left: Number of Volunteers
    ax.text(0.25, 0.37, f"{int(lite_people):,}", color='white', 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.25, 0.27, "Total Volunteers", color=text_muted, 
            fontsize=11, ha='center')

    # Bottom Right: KMs Cleaned
    ax.text(0.75, 0.37, f"{lite_km:.1f}", color=text_highlight, 
            fontsize=32, fontweight='bold', ha='center')
    ax.text(0.75, 0.27, "Kilometers Surveyed", color=text_muted, 
            fontsize=11, ha='center')

    # --- GRID DIVIDER LINES ---
    # Horizontal separator line
    ax.plot([0.1, 0.9], [0.5, 0.5], color='#4A5568', lw=1, alpha=0.5)
    # Vertical separator line
    ax.plot([0.5, 0.5], [0.2, 0.8], color='#4A5568', lw=1, alpha=0.5)

    # Save the modern KPI block out as an image card
    plt.tight_layout()
    plt.savefig(graphsout + '/summary_kpi_card.png', dpi=300, bbox_inches='tight', 
                facecolor=bg_color, edgecolor='none')
    plt.close()
    
    lite_DRS = []
    for index,i in lite.iterrows():
        if i['Categories - Drinks Containers']==True:
            lite_DRS.append(1)
            
    DRS_lite = sum(lite_DRS)
    
    lite_EPR = []
    for index,i in lite.iterrows():
        if i['Categories - Sweets / Snacks / Food']==True:
            lite_EPR.append(1)
            
    EPR_lite = sum(lite_EPR)
    
    lite_pet = []
    for index,i in lite.iterrows():
        if i['Categories - Pet Stuff']==True:
            lite_pet.append(1)
            
    pet_lite = sum(lite_pet)
    
    data = [DRS_lite, EPR_lite, pet_lite]
    data_labels = ['DRS', 'pEPR', 'pet related']
    
    fig = plt.figure(figsize=(9, 4))
    fig.patch.set_facecolor(bg_color)
    
    fig.suptitle(
        'Presence of SUP categories in lite data submitted',
        fontsize=16,
        fontweight='bold',
        color='white'
    )
    
    for i, d in enumerate(data):
        ax = plt.subplot(1, 3, i + 1)
        ax.set_facecolor(bg_color)
    
        labels = [f'{data_labels[i]}','not present']
        values = [d, subs]
        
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
        
        colors = ['#223B18','#3D6A2C']
        
        wedges, texts, autotexts = ax.pie(
            values,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            startangle=140,
            counterclock=False,
            textprops=dict(**afont)
            )
        
        for autotext in autotexts:
            autotext.set_color('white')           #text inside wedges    
            autotext.set_weight('bold')             

        plt.title(f"{data_labels[i]}", fontdict = tfont)
        
        
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.gcf().set_facecolor(bg_color)

    plt.savefig(graphsout + 'lite_composition.png', dpi=300, facecolor = bg_color, edgecolor='none')
    plt.close()
    
    
    
    lite_AIcols = ['Animal Interaction - No',
               'Animal Interaction - Chew Marks','Animal Interaction - Death']
    AI_subs = lite[lite_AIcols].any(axis=1).sum()
    lite_AI = (lite['Animal Interaction - Chew Marks'] | lite['Animal Interaction - Death']).sum()
    lite_death = lite['Animal Interaction - Death'].sum()
    not_AI = lite['Animal Interaction - No'].sum()
    
    values = [not_AI, lite_AI, lite_death]
    labels = ['No observed animal interaction', 'Animal Interaction', 'Evidence of Death']
    colors = ['#223B18', '#3D6A2C', '#3D6A2C']
    
    afont = {'family' : 'sans-serif',
        'weight' : 'normal',
        'size'   : 10,
        'color' : 'white'
        }


    fig, ax = plt.subplots(figsize=(6, 6),  facecolor=bg_color)
    
    ax.set_facecolor(bg_color)

    wedges, texts, autotexts = ax.pie(
        values, 
        labels=labels, 
        colors=colors, 
        autopct='%1.1f%%', 
        startangle=90, 
        counterclock=False,
        textprops=dict(**afont)
        )


    wedges[2].set_hatch('////') 

    autotexts[1].set_text(f"{lite_AI:.1f}%")
    #autotexts[0].set_color('#1A202C') #paler
    autotexts[1].set_color('white')    # Main AI total text
    autotexts[2].set_color('white')    # Death subset text



    ax.set_title("Animal Interaction with Single-use Pollution", fontsize=15, fontweight='bold', color='white', pad=20)

    plt.tight_layout()
    plt.savefig(graphsout + 'AI_pie_chart.png', dpi=300, bbox_inches='tight', 
                facecolor = bg_color, edgecolor='none')
    plt.close
    
    
def loughrigg_linegraph(TFTin, folderout):
    
    # Load your data
    df = pd.read_csv(TFTin)
    
    # Define colors and fonts
    bg_color = '#312e30'
    line_colors = {
        'Total Items': '#84C26C',
        'DRS': '#223B18',
        'EPR': '#3D6A2C',
        'Dog Poo': '#599B40'
    }
    
    afont = {'family': 'sans-serif', 'weight': 'normal', 'size': 12, 'color': 'white'}
    tfont = {'family': 'sans-serif', 'weight': 'bold', 'size': 18, 'color': 'white'}
    
    # Create the figure and axis
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=bg_color)
    ax.set_facecolor(bg_color)
    
    # Plot lines for each category
    ax.plot(df['Date_TrailClean'], df['TotItems'], color=line_colors['Total Items'], label='Total Items', marker='o')
    ax.plot(df['Date_TrailClean'], df['DRS'], color=line_colors['DRS'], label='DRS', marker='o')
    ax.plot(df['Date_TrailClean'], df['EPR'], color=line_colors['EPR'], label='EPR', marker='o')
    ax.plot(df['Date_TrailClean'], df['poo'], color=line_colors['Dog Poo'], label='Dog Poo', marker='o')
    
    # Add percentage labels for each line (optional)
    for idx, row in df.iterrows():
        x = row['Date_TrailClean']
    
        # Total Items
        total = row['TotItems']
        if total > 0:
            ax.text(x, row['TotItems'], f'{row["TotItems"]}', ha='center', va='bottom', color='white', fontsize=9)
    
        # DRS
        if row['DRS'] > 0:
            ax.text(x, row['DRS'], f'{row["DRS"]}', ha='center', va='bottom', color=line_colors['DRS'], fontsize=9)
    
        # EPR
        if row['EPR'] > 0:
            ax.text(x, row['EPR'], f'{row["EPR"]}', ha='center', va='bottom', color=line_colors['EPR'], fontsize=9)
    
        # Dog Poo
        if row['poo'] > 0:
            ax.text(x, row['poo'], f'{row["poo"]}', ha='center', va='bottom', color=line_colors['Dog Poo'], fontsize=9)
    
    # Styling
    ax.set_xlabel('Date', **afont)
    ax.set_ylabel('Total Items', **afont)
    ax.set_title('Items per Trail Clean Breakdown', **tfont, pad=15)
    ax.set_ylim(0, None)
    ax.legend(facecolor=bg_color, edgecolor='white', labelcolor='white')
    
    # Rotate x-axis labels to prevent overlapping
    plt.xticks(rotation=45, ha='right')
    ax.tick_params(colors='white', which='both')
    
    for spine in ax.spines.values():
        spine.set_color('white')
    
    # Save the figure
    plt.savefig(folderout + '/total_items_line_graph.png', bbox_inches='tight', facecolor=bg_color, edgecolor='none')
    plt.close()
    
        
        
        
            
    
    


    
    
    
    
    
    
    
    
    