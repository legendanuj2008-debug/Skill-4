from abc import ABC, abstractmethod
import os

# ==============================================================================
# CONCEPT 1: COMPOSITION ("HAS-A" RELATIONSHIP)
# What it is: Building complex classes by embedding instances of other classes.
# Real-Time Purpose: A Product "HAS-A" Location. This separates location logic 
# (rack/aisle management) from product pricing logic so location changes don't 
# break inventory code.
# ==============================================================================
class Location:
    def __init__(self, rack: str):
        self.rack = rack  # Physical rack identifier in the warehouse

# ==============================================================================
# CONCEPT 2: ABSTRACTION (CONTRACT & BLUEPRINT)
# What it is: Defining a template using ABC and @abstractmethod that CANNOT be 
# instantiated directly and FORCES subclasses to implement required behavior.
# Real-Time Purpose: Prevents programmers from creating incomplete "generic" products.
# Every product MUST define its own storage fee calculation.
# ==============================================================================
class BaseProduct(ABC):
    def __init__(self, name: str, price: float, rack: str):
        self.name = name
        self.price = price
        self.loc = Location(rack)  # [COMPOSITION IN ACTION] Product owns a Location
        
        # ======================================================================
        # CONCEPT 3: ENCAPSULATION (DATA PROTECTION)
        # What it is: Restricting direct access to internal state using single 
        # underscore (_stock) convention.
        # Real-Time Purpose: Prevents external code from setting unsafe negative 
        # stock levels (e.g., item._stock = -50). Access is strictly controlled.
        # ======================================================================
        self._stock = 10  # Protected internal inventory count

    @abstractmethod
    def calc_fee(self, days: int) -> float:
        """Abstract method: Subclasses MUST implement their specific fee rules."""
        pass

# ==============================================================================
# CONCEPT 4: INHERITANCE ("IS-A" RELATIONSHIP)
# What it is: A subclass automatically inherits attributes and behavior from a base class.
# Real-Time Purpose: TechItem "IS-A" BaseProduct and FreshItem "IS-A" BaseProduct.
# Both get name, price, location, and stock features for FREE without repeating code.
# ==============================================================================
class TechItem(BaseProduct):
    def calc_fee(self, days: int) -> float:
        # Tech items need climate-controlled storage (Rs 2.50/day)
        return days * 2.50

class FreshItem(BaseProduct):
    def calc_fee(self, days: int) -> float:
        # Perishable items need cold-chain refrigeration (Rs 5.00/day)
        return days * 5.00

# ==============================================================================
# CONCEPT 5: POLYMORPHISM (DYNAMIC METHOD DISPATCH)
# What it is: Calling the same method name (calc_fee) on different objects, 
# and each object executes its own class-specific implementation automatically.
# Real-Time Purpose: A single inventory loop processes mixed products WITHOUT 
# needing ugly, hard-to-maintain 'if-else' type-checking blocks!
# ==============================================================================
inventory = [
    TechItem("Laptop", 999.0, "Aisle A-1"),
    FreshItem("Organic Milk", 4.0, "Cold-Room B")
]

print("--- WAREHOUSE STORAGE FEE REPORT ---")
for item in inventory:
    # [POLYMORPHISM] Python automatically calls TechItem.calc_fee or FreshItem.calc_fee!
    fee = item.calc_fee(days=3)
    print(f"[{item.name}] stored at {item.loc.rack} -> 3-Day Holding Fee: Rs.{fee:.2f}")

# ==============================================================================
# DEFENSIVE SECURITY & ERROR HANDLING
# Rule 1: Secrets - Use os.getenv() instead of hardcoding API keys.
# Rule 2: Input Sanitization - Use explicit int() with try-except instead of dangerous eval().
# Rule 3: Error Masking - Present clean user messages instead of raw crash stack traces.
# ==============================================================================
api_key = os.getenv("WAREHOUSE_API_KEY", "DEV_KEY_SAFE_FALLBACK")