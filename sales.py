text = input("Enter the text: ").lower()
if  "price" in text or "buy" in text:
             print("Category : Sales")

elif  "failed" in text or "error" in text:
              print("Category : Support")

else:
              print("Category : General Inqury")
             
