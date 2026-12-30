from enum import Enum

class BusinessOperationLeftOut(str, Enum):
    Phone = "phone",
    FirstName = "firstName",
    LastName = "lastName",
    TimeZone = "timeZone",
    Country = "country",
    Locale = "locale",
    Birthday = "birthday",
    City = "city",
    Avatar = "avatar",

