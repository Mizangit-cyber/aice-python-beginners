name = " marzuq adedokun"
email = " marzuqadedokun@gmail.com "
phone = "  &&094-50-74-740&&&  "

Name = name.strip().title()
Email = email.strip()
Phone = phone.replace("&","").replace("-","").strip()

print(f"Name:{Name}")
print(f"Email:{Email}")
print(f"Phone:{Phone}")
