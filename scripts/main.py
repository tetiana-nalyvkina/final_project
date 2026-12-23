import pandas as pd
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_rows", None)

import sys
from load_data import open_data
from messeges import further_analysis_intro_messege, statistics_again_messege, sorting_intro_messege, top_3_messege, score_intro_messege
from messeges_2 import bar_chart_messege, boxplot_messege, scatter_plot_messege,gender_mean_score_messege
from explore import explore_data
from questions import statistics
from plots import histogram_of_selected_subject


df = open_data()

explore_data()
further_analysis_intro_messege()
statistics()
statistics_again_messege()
sorting_intro_messege()
top_3_messege()
gender_mean_score_messege()
score_intro_messege()
histogram_of_selected_subject()
boxplot_messege()
bar_chart_messege()
scatter_plot_messege()

sys.exit("That's it for today! Come with another data later :)")
