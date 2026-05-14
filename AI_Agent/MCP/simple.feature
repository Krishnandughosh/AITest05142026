Scenario: User navigates to the http://www.eaapp.somee.com/
    Given Navigate to a URL http://www.eaapp.somee.com/
    When Click an element on the page "Login"
    Then Get the title of the page
    And Verify the title of the page is "Sign In — EA Employee App"
    Then Fill in the "User Name" field with "admin"
    And Fill in the "Password" field with "password"
    And Click an element on the page "Sign in"
    Then Get the title of the page
    And Verify the title of the page is "Home - EAEmployee"
    Then Get the text of the element "Manage"
    And Verify the text of the element "Hello admin!"  