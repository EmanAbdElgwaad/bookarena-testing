Feature: Loans left after borrowing
  A member sees how many more books they can borrow.

  Scenario: First borrow shows four loans left
    Given a registered member
    And the library has 6 books
    When the member borrows 1 books
    Then the confirmation says the member can borrow 4 more books

  Scenario: Fifth borrow shows no loans left
    Given a registered member
    And the library has 6 books
    When the member borrows 5 books
    Then the confirmation says the member can borrow 0 more books

  Scenario: Returning a book frees a slot
    Given a registered member
    And the library has 6 books
    And the member has borrowed 5 books
    When the member returns book 1
    And the member borrows book 6
    Then the confirmation says the member can borrow 0 more books
