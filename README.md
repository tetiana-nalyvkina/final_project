**Oral exam date:** 18 December

# DATA
Data in the repo: Dataset that stores information about the performance of senior students of a (very large) fictional high school at the end of their final semester.One row contains grades and personal details of each student.
Source: https://www.kaggle.com/datasets/mexwell/student-scores <br>
**NOTE: almost any numeric data in CSV can be used for analysis**

# FILES & FUNCTIONS

## Load_data
Opens your file if present
Otherwise writes you a friendly message

## Explore (Q1)
### explore_data
Creates short summary in TXT file with shape, data types, first 10 rows of the dataframe, missing values and gives an example of categories for one random column <br>
e.g. summary for biology_score column:<br>
Statistics for biology_score <br>
| Parameter | Value |
| :--- | ---: |
| count  | 2000.00 |
| mean   |   79.58 |
| std    |   13.72 |
| min    |   30.00 |
| 25%    |   69.00 |
| 50%    |   81.00 |
| 75%    |   91.00 |
| max    |  100.00 |
Name: biology_score, dtype: float64


## Questions & Questions_2
Stores almost all functions used in the **Main**
### statistics
Creates a TXT file with short statistical summary for chosen column. Contains number of values, max,min, mean, standard deviation, 25% , 50% (median), 75%. Also works for entire file.

### sorting
Performs ascendent or descendent sorting of entire data by one selected numeric category. Returns result as TXT.
  
### top_3 (Q2)
Returns all information about 3 smallest or largest values in the selected column. Returns result as TXT.

### numeric_columns_list
Makes a list of names of columns that contain only numeric values. Columns with str,bool etc are excluded. 

### mean_score_male_female (Q3)
Counts mean score for selected subject, returns TXT file with mean values for male and female students, also counts number of members for each group. <br>
e.g. average scores for history: <br>

Mean scores for male and female students in history_score:
| Gender | Mean Score |
| :--- | ---: |
| `female` | 80.50 |
| `male` | 80.17 |

Count of scores for male and female students in history_score:
| Gender | Count |
| :--- | ---: |
| `female` | 1002 |
| `male` | 998 |


## Messeges & Messeges_2
Contains functions for most of the messages returning in terminal during running

## Plots
Contains functions for building each plot.

### histogram_of_selected_subject
 Works only when some columns contain 'score' in their name, otherwise stops the run. Makes a histogram of achivements for selected subject, returns result as PNG. Answers the question **How achievements in chosen subject are distributed through the students?**

 ### boxplot_job
 Works only when some columns contain 'score' in their name, otherwise stops the run. Makes a histogram of achivements for selected subject, returns result as PNG. Answers the question <br>
 **Is there any difference between achivements of students and their employment?**<br>
**Answer:** looks like there is no difference due to the fact that data is widespread and means of each group (employed and unemployed) are quite similar.

### bar_chart
Builds a bar chart about averege score per subject, returns a png in 'results'

### scatter_plot
Builds a scatter-plot about dependence between days when student was absent and number of self-study hours per week, returns a png in 'results'


# WHAT TO IMROVE
-- some fragments in different functions are repeated and can be replaced with another simple function <br>
-- code is quite nested and can be simplified overall <br>
-- a lot of functions for general and more specific analysis can be added 

# HOW TO RUN

git clone https://github.com/tetiana-nalyvkina/final_project.git <br>
cd final_project/ <br>
python3 scripts/main.py <br>

**If 'there is no CSV file', but you see it in folder - check your current dirrectory! It must be final_project/**

One script will tell you everything, file in **data/** can be changed