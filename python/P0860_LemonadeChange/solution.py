class Solution(object):

    def can_give_change(self, bills, cash_register, i):
        success = True
        if bills[i] == 20:
            if cash_register[1] > 0 and cash_register[0] > 0:
                cash_register[1] -= 1
                cash_register[0] -= 1
            elif cash_register[0] >= 3:
                cash_register[0] -= 3
            else:
                success = False
        elif bills[i] == 10:
            if cash_register[0] > 0:
                cash_register[0] -= 1
            else:
                success = False
        return success

    def update_cash_register(self, bills, cash_register, i):
        if bills[i] == 5:
            cash_register[0] += 1
        elif bills[i] == 10:
            cash_register[1] += 1
        else:
            cash_register[2] += 1

    def lemonadeChange(self, bills):
        """
        :type bills: List[int]
        :rtype: bool
        """

        i = 0
        #               $5 $10 $20
        cash_register = [0, 0, 0]

        max_cust = len(bills)

        can_provide_change = True

        while i < max_cust and can_provide_change:
            if bills[i] > 5:
                if self.can_give_change(bills, cash_register, i):
                    self.update_cash_register(bills, cash_register, i)
                else:
                    can_provide_change = False
            else:
                self.update_cash_register(bills, cash_register, i)
            i += 1

        return can_provide_change


if __name__ == "__main__":
    sol = Solution()

    # Example 1: exact change can be provided for all customers
    assert sol.lemonadeChange([5, 5, 5, 10, 20]) is True, "Failed on [5, 5, 5, 10, 20]"

    # Example 2: insufficient $5 bills for the last customer
    assert sol.lemonadeChange([5, 5, 10, 10, 20]) is False, "Failed on [5, 5, 10, 10, 20]"

    # Greedy priority check: must give $10 + $5 for $20 instead of three $5 bills
    assert sol.lemonadeChange([5, 5, 5, 10, 20, 10, 10]) is False, "Failed when running out of $5 bills"
    assert sol.lemonadeChange([5, 5, 5, 10, 20, 10]) is True, "Failed on greedy $10+$5 priority"

    # Edge case: first customer pays with $10 or $20 (empty register)
    assert sol.lemonadeChange([10]) is False, "Failed when starting with $10"
    assert sol.lemonadeChange([20]) is False, "Failed when starting with $20"

    # Edge case: single $5 bill
    assert sol.lemonadeChange([5]) is True, "Failed on single $5 bill"

    print("All tests passed successfully!")
