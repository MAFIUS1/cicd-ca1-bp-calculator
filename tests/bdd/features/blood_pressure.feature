Feature: Blood Pressure Category Calculation
  As a healthcare professional
  I want to enter a blood pressure reading
  So that I can determine the patient's blood pressure category

  Scenario Outline: Classify blood pressure reading
    Given I have a systolic reading of <systolic>
    And I have a diastolic reading of <diastolic>
    When I calculate the blood pressure category
    Then the category should be "<category>"

    Examples:
      | systolic | diastolic | category                 |
      | 80       | 50        | Low Blood Pressure       |
      | 90       | 60        | Ideal Blood Pressure     |
      | 110      | 70        | Ideal Blood Pressure     |
      | 119      | 79        | Ideal Blood Pressure     |
      | 120      | 70        | Pre-High Blood Pressure  |
      | 130      | 85        | Pre-High Blood Pressure  |
      | 139      | 89        | Pre-High Blood Pressure  |
      | 140      | 85        | High Blood Pressure      |
      | 150      | 95        | High Blood Pressure      |
      | 190      | 100       | High Blood Pressure      |

  Scenario: Minimum systolic triggers low category
    Given I have a systolic reading of 71
    And I have a diastolic reading of 40
    When I calculate the blood pressure category
    Then the category should be "Low Blood Pressure"

  Scenario: Pulse pressure is calculated correctly
    Given I have a systolic reading of 120
    And I have a diastolic reading of 80
    When I calculate the blood pressure category
    Then the pulse pressure should be 40
    And the pulse pressure status should be "Normal"

  Scenario: Elevated pulse pressure is flagged
    Given I have a systolic reading of 160
    And I have a diastolic reading of 90
    When I calculate the blood pressure category
    Then the pulse pressure should be 70
    And the pulse pressure status should be "High"
