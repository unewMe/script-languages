from datetime import datetime


class TimeCounter:
    """Class for adding the year to the timestamp if the month "resets" to January."""
    __current_year: int
    __last_month: int | None
    dformat: str

    def __init__(self, dformat='%b %d %H:%M:%S'):
        self.__current_year = datetime.now().year
        self.__last_month = None
        self.dformat = dformat

    def parse_timestamp(self, timestamp: str) -> datetime:
        # Parsing the date without the year
        temp_date = datetime.strptime(timestamp, self.dformat)
        month = temp_date.month

        # If the month "resets" to January, increment the year
        if self.__last_month == 12 and month == 1:
            self.__current_year += 1
        self.__last_month = month  # Updating the last processed month

        # Return the full date with the adjusted year
        return temp_date.replace(year=self.__current_year)
