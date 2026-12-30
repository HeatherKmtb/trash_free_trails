#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 16 11:29:44 2026

@author: heatherfriendship
"""

import pandas as pd
import glob
import os
import matplotlib.pyplot as plt

def regroup_dfs(folderin, folderout, years, data):
    """
    A function which reads in the outputs from each month of TFT monthly
    morsels and concats them together. For 2025 onwards ONLY
    
    Parameters
    ----------
    
    folderin: string
             path to Monthly_stats input folder 
            
    folderout: string
           path for folder to save new dfs in
           
    years: list
           list of years you have data for e.g. ['2025','2026']
           
    data: string
            name of data to concat e.g. 'output'

    """
    months = ['01','02','03','04','05','06','07','08','09','10','11','12']
    
    dfs = []
    for year in years:
        for month in months:
            file = folderin + year + '/' + year + '_' + month + '/output/' + data + '.csv'
            df = pd.read_csv(file, index_col=None, header=0)
            df['date'] = pd.to_datetime(f"{year}-{month}-01")

            dfs.append(df)

    output = pd.concat(dfs, axis=0, ignore_index=True)
    
    output.to_csv(folderout + data + '.csv', index=False)
    
    
    
def plot_timeseries_single_col(folderin, column, plot_title):
    """
    A function which takes the regrouped morsels data and plots a line graph
    
    Parameters
    ----------
    
    folderin: string
             path to Monthly_stats input folder 
            
    column: string
           name of column to plot
           
    plot_title: string
           title for your graph

    """    
    
def plot_submissions_timeseries(folderin, folderout): 
    """
    A function which takes the regrouped morsels data and plots a line graph
    
    Parameters
    ----------
    
    folderin: string
             path to Monthly_stats input folder 
           
    plot_title: string
           title for your graph
           
    folderout: string
            path to folder to save plot
    """   
    
    df = pd.read_csv(folderin + 'overview.csv')
    
    
    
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
    
    colors = ['#5C9E4E','#3D6A2C','#599B40','#84C26C']
    columns = ['total_count','total_lite',  'total_survey', 'total_experience']
    
    fig, ax = plt.subplots(figsize=(9, 5), facecolor=bg_color)
    ax.set_facecolor(bg_color)

    for col, c in zip(columns, colors):
        ax.plot(
        df['date'],
        df[col],
        marker='o',
        color=c,
        linewidth=2,
        label=col
        )
        
    ax.tick_params(colors='white', which='both')
    for spine in ax.spines.values():
        spine.set_color('white')

    ax.set_xlabel('Date', **afont)
    ax.set_ylabel('Number of submissions', **afont)
    ax.set_title('Number of submissions per month per type', **tfont)
    ax.tick_params(rotation=45)
    ax.legend(facecolor=bg_color, edgecolor='white', labelcolor='white')
    ax.grid(True, alpha=0.3)
    fig.tight_layout()

    fig.savefig(f'{folderout}/submissions.png', dpi=300)
    plt.show()


def create_individuals_files(year_folder, folderout): 
    """
    A function which takes the regrouped morsels data and plots a line graph
    
    Parameters
    ----------
    
    folderin: string
             path to Monthly_stats input folder 
           
    plot_title: string
           title for your graph
           
    folderout: string
            path to folder to save plot
    """   
    
    df1 = pd.read_csv(year_folder + 'lite/lite_2025.csv')
    new = df1[df1['Title'] == 'Huw Morgan']
    
    months = [1,2,3,4,5,6,7,8,9,10,11,12]
    
    results = pd.DataFrame(columns = ['month','submissions'])
    for month in months:
        df2 = new[new['month']==month]
        subs = len(df2)
        new_row = pd.DataFrame([{'month':month,'submissions':subs}])
        results = pd.concat([results, new_row], ignore_index = True)
        
    results.to_csv(folderout + 'Morgan.csv', index=False)    


def create_individuals_plot(folderin, folderout): 
    """
    A function which takes the regrouped morsels data and plots a line graph
    
    Parameters
    ----------
    
    folderin: string
             path to Monthly_stats input folder 
           
    plot_title: string
           title for your graph
           
    folderout: string
            path to folder to save plot
    """       
    df = pd.read_csv(folderin + 'overview.csv')
    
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
    
    colors = ['#5C9E4E','#3D6A2C','#599B40','#84C26C', '#508591']
    columns = ['total_count','total_lite',  'total_survey', 'total_experience','total_huw']
    
    fig, ax = plt.subplots(figsize=(9, 5), facecolor=bg_color)
    ax.set_facecolor(bg_color)

    for col, c in zip(columns, colors):
        ax.plot(
        df['date'],
        df[col],
        marker='o',
        color=c,
        linewidth=2,
        label=col
        )
        
    ax.tick_params(colors='white', which='both')
    for spine in ax.spines.values():
        spine.set_color('white')

    ax.set_xlabel('Date', **afont)
    ax.set_ylabel('Number of submissions', **afont)
    ax.set_title('Number of submissions per month per type', **tfont)
    ax.tick_params(rotation=45)
    ax.legend(facecolor=bg_color, edgecolor='white', labelcolor='white')
    ax.grid(True, alpha=0.3)
    fig.tight_layout()

    fig.savefig(f'{folderout}/submissions_Huw.png', dpi=300)
    plt.show()    
    
