QUERIES = {

    "View All Students":
        "SELECT * FROM Students",

    "Students Older Than 20":
        "SELECT * FROM Students WHERE Age > 20",

    "Count Students":
        "SELECT COUNT(*) AS Total FROM Students",

    "Computer Science Students":
        """
        SELECT *
        FROM Students
        WHERE Course='Computer Science'
        """

}