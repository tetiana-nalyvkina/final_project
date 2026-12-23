def bar_chart_messege():
    from plots import bar_chart
    while True:
        print("Do you want to build a bar chart of average scores? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            bar_chart()
        elif response == "no" or response == "n":
            return
        else:
            print("Please enter 'yes' or 'no'")

def boxplot_messege():
    from plots import boxplot_job
    import sys
    while True:
        print("Do you want to build a boxplot subject-employment? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            boxplot_job()
        elif response == "no" or response == "n":
            return
        else:
            print("Please enter 'yes' or 'no'")

def scatter_plot_messege():
    from plots import scatter_plot
    while True:
        print("Do you want to build a scatter plot self-study hours - absence days? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            scatter_plot()
        elif response == "no" or response == "n":
            return
        else:
            print("Please enter 'yes' or 'no'")

def gender_mean_score_messege():
    from questions_2 import mean_score_male_female
    while True:
        print("Do you want to calculate the mean score for male and female students? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            mean_score_male_female()
        elif response == "no" or response == "n":
            return
        else:
            print("Please enter 'yes' or 'no'")