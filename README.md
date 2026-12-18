# Zomato Exploratory Data Analysis

## Project Overview

This project explores a Zomato restaurant dataset using Python. It
examines restaurant categories, customer votes, ratings, online-ordering
and table-booking availability, and the approximate cost for two people.
Pandas is used to prepare and summarize the data, while Matplotlib and
Seaborn are used to visualize patterns.

## Objectives

-   Inspect the dataset structure and summary statistics.
-   Prepare rating values and column names for analysis.
-   Check for missing values and duplicate records.
-   Compare restaurant types by votes, record count, average rating, and
    estimated cost.
-   Explore the relationship between ratings, votes, and online-ordering
    availability.

## Tools and Libraries

-   Python
-   Jupyter Notebook
-   Pandas
-   NumPy
-   Matplotlib
-   Seaborn

## Dataset

The supplied CSV contains **148 restaurant records and 7 columns**:

  Column                          Description
  ------------------------------- ---------------------------------
  `Restaurant Name`               Restaurant name
  `Online_Order`                  Online-order availability
  `Book_Table`                    Table-booking availability
  `Rate`                          Rating in `x/5` format
  `Votes`                         Number of customer votes
  `Approx_Cost(For Two People)`   Approximate cost for two people
  `Listed_In(Type)`               Restaurant category

The notebook loads the file `zomato_data(1).csv` into a Pandas
DataFrame.

## Data Cleaning

-   Converted ratings from text such as `4.1/5` to numeric values by
    extracting the value before `/`.
-   Standardized column names to lowercase.
-   Renamed `approx_cost(for two people)` to `approx_cost`.
-   Checked missing values and duplicate rows.

**Data quality result:** The dataset contains no missing values and no
fully duplicated rows.

## Exploratory Data Analysis Questions

The project addresses these ten questions using grouped summaries and
visualizations:

1.  How many customer votes has each restaurant type received?
2.  How many restaurants offer table booking?
3.  Which five restaurants have the highest number of votes?
4.  Is there a relationship between restaurant ratings and customer
    votes?
5.  What is the average rating for each restaurant type?
6.  Which restaurant type is most common in the dataset?
7.  What ratings do restaurants most commonly receive?
8.  Which restaurant type has the highest average cost for two people?
9.  Do restaurants offering online ordering have higher ratings?
10. Which restaurant types have more records without online ordering?

## Key Findings

-   **Restaurant category:** Dining is the largest category, with 110 of
    148 records (74.3%).
-   **Customer votes by category:** Dining has the highest total, with
    20,363 votes.
-   **Table booking:** 8 records (5.4%) offer table booking; 140 (94.6%)
    do not.
-   **Most-voted restaurants:** Empire Restaurant leads with 4,884
    votes, followed by Meghana Foods with 4,401. Onesta appears twice
    among the top five records.
-   **Ratings and votes:** Ratings and votes have a moderate positive
    correlation (approximately 0.49); this association does not imply
    causation.
-   **Average rating by category:** Other has the highest mean rating
    (3.91), followed by Buffet (3.84), Cafes (3.77), and Dining (3.57).
-   **Rating distribution:** The overall mean is 3.63, the median is
    3.7, and the mode is 3.8. Observed ratings range from 2.6 to 4.6.
-   **Average cost for two:** Buffet has the highest mean approximate
    cost (671.43), followed by Other (668.75), Cafes (545.65), and
    Dining (357.27).
-   **Online ordering and ratings:** Records with online ordering have a
    higher average rating (3.86) than records without it (3.49).
-   **Online ordering by category:** Dining has the most records without
    online ordering, with 77 marked `No` and 33 marked `Yes`.

## Conclusion

In this sample, Dining is the largest restaurant category and receives
the most customer votes, while Buffet has the highest average
approximate cost for two. The Other category has the highest mean
rating, but includes few records. Table booking is uncommon, and
online-ordering availability is associated with higher ratings. These
findings describe only the 148 supplied records and should not be
generalized to all Zomato restaurants.
