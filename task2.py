stk_prices={"AAPL":180,"TSLA":250,"GOOG":150,"MSFT":420,"AMZN":190}
tot_value=0
portfolio_sum=[]
print("----STOCK PORTFOLIO TRACKER----")
while True:
    stk_name=input("Enter stock name( or done to finish):").upper()
    if stk_name=="DONE":
        break
    if stk_name not in stk_prices:
        print("stock not found")
        continue
    stk_qnt=int(input("Enter Quantity:"))
    investment=stk_prices[stk_name]*stk_qnt
    tot_value=tot_value+investment
    portfolio_sum.append(f"{stk_name}-{stk_qnt} shares -${investment}")
print("\nPortfolio summary")
for item in portfolio_sum:
    print(item)
print(f"\nTotal investment value = ${tot_value}")

save=input("\n Save result to file(yes/no):").lower()
if save=="yes":
    with open("task2.txt","w") as file:
        file.write("Stock portfolio report\n")
        for item in portfolio_sum:
            file.write(item + "\n")
        file.write(f"Total investment value=${tot_value}")
    print("Report saved to task2.txt")