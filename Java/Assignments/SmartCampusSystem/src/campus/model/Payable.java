package campus.model;

import campus.security.Authenticatable;

/**
 * Unit 2: Role-based interface for financial/stipend payout computation.
 */
public interface Payable {
    double computeMonthlyPayout();
}
