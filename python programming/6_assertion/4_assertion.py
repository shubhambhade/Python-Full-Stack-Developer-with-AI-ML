def calculate_percentage(obtained_mark, total_mark):

    assert total_mark > 0, "total marks must be positive"

    assert 0 <= obtained_mark <= total_mark, "Obtained marks must be within the valid range"

    percentage = (obtained_mark/ total_mark)*100

    return percentage

result = calculate_percentage(450, 500)
print("Total Percentage : ", result)