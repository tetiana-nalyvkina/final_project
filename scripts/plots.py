
from messeges import score_choice_messege, further_analysis_inv_input_messege


def histogram_of_selected_subject(): #visualisation of grades for selected subject
    import matplotlib.pyplot as plt
    from messeges import further_analysis_inv_input_messege, score_choice_messege 
    import pandas as pd
    from load_data import open_data
         
    df = open_data()
    score_columnns = [col for col in df.select_dtypes(include="number").columns if "score" in col]
         
    while True:
        selected_column = score_choice_messege()
        if selected_column in score_columnns:
            break
        else:
           further_analysis_inv_input_messege()
    
    fig, ax = plt.subplots()            
    ax.hist(df[selected_column])  
    ax.set_xlabel("Grade")   
    ax.set_ylabel("Number of students")
    ax.set_title(f"Student performance {selected_column}")
    fig.savefig(f"results/performance_{selected_column}",dpi=300)
    print("Check 'resuls' directory for the result")

def boxplot_job(): #visualisation of grades for employed and unemployed students for selected subject
    import matplotlib.pyplot as plt
    from messeges import further_analysis_inv_input_messege, score_choice_messege 
    import pandas as pd
    from load_data import open_data
         
    df = open_data()
    score_columnns = [col for col in df.select_dtypes(include="number").columns if "score" in col]
         
    while True:
        selected_column = score_choice_messege()
        if selected_column in score_columnns:
            break
        else:
           further_analysis_inv_input_messege()

    employed = (df.loc[df['part_time_job'] == True, selected_column].tolist())
    unemployed = (df.loc[df['part_time_job'] == False, selected_column].tolist())
    fig, ax = plt.subplots() 
    ax.boxplot([employed, unemployed], tick_labels=['Employed', 'Unemployed'], meanline=True, showmeans=True, patch_artist=True)
    ax.set_ylabel("Grade")
    ax.set_title(f"Student performance {selected_column} by employment status")
    fig.savefig(f"results/boxplot_{selected_column}", dpi=300)
    print("Check 'results' directory for the result")

def bar_chart():
    import matplotlib.pyplot as plt 
    import pandas as pd
    from load_data import open_data
         
    df = open_data()
    score_columnns = [col for col in df.select_dtypes(include="number").columns if "score" in col]
    score_df = df[score_columnns]

    fig, ax = plt.subplots()
    mean_score = score_df.mean()
    ax.bar(score_df.columns, mean_score,color="#abf06a", edgecolor="black",width=0.5)
    ax.tick_params(axis="x", rotation=45)
    ax.set_xlabel("Subjects")
    ax.set_ylabel("Average Grade")
    ax.set_title("Average Student Performance by Subject")
    plt.tight_layout()
    fig.savefig(f"results/boxplot_bar_chart", dpi=300)
    print("Check 'results' directory for the result")
    
def scatter_plot():
    import matplotlib.pyplot as plt 
    import pandas as pd
    from load_data import open_data

    df = open_data()
    fig, ax = plt.subplots()
    ax.scatter(df['absence_days'], df['weekly_self_study_hours'], color="#f06a6a", edgecolor="black")
    ax.set_xlabel("Absence Days")
    ax.set_ylabel("Weekly Self-Study Hours")
    ax.set_title("Relationship between Absence Days and Weekly Self-Study Hours")
    plt.tight_layout()
    fig.savefig(f"results/scatter_plot", dpi=300)
    print("Check 'results' directory for the result")
