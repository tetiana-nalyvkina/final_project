def mean_score_male_female():
    import pandas as pd
    from load_data import open_data
    from questions import numeric_columns_list
    from messeges import further_analysis_inv_input_messege, score_choice_messege        

    df = open_data()
    numeric_columns = numeric_columns_list()
         
    while True:
        selected_column = score_choice_messege()   
        if selected_column in numeric_columns:
            break
        else:
            further_analysis_inv_input_messege()

    mean_scores = df.groupby("gender")[selected_column].mean().round(2)
    count_scores = df.groupby("gender")[selected_column].count()
    with open (f'results/mean_scores_male_female_{selected_column}.txt', 'w') as out:
        out.write(f"Mean scores for male and female students in {selected_column}:\n{mean_scores}\n\nCount of scores for male and female students in {selected_column}:\n{count_scores}")
        print("Please check the 'results' directory for the mean scores (txt file)")
