# 10 – State Pattern

**Family:** Behavioural · **Practice:** [NeetCode – State](https://neetcode.io/problems/state/question)

## Real-world scenarios (read this first)

> **In short:** use State when an object goes through **clear stages (a lifecycle)**, and **the same action behaves differently in each stage**.

### Where you will use it
1. **Order lifecycle (e-commerce, food delivery).** Placed → Paid → Packed → Shipped → Delivered, or Cancelled / Returned. "Cancel" is allowed when Placed, needs a refund when Paid, and is refused when Delivered.
2. **Vending machine and ATM.** No card → card inserted → PIN verified → transaction → done. Pressing "withdraw" before the PIN does nothing; after, it gives cash.
3. **Elevator.** Idle, moving up, moving down, doors open, under maintenance. A floor request is handled differently in each.
4. **Media player.** Playing, paused, stopped, buffering. The same play/pause button does different things in each state.
5. **Document / ticket workflows.** Draft → In review → Approved → Published (or Rejected). JIRA tickets: To do → In progress → Review → Done. Each state decides who can edit and which moves are allowed.
6. **Traffic lights and game characters.** Red → green → yellow. A game hero: standing, running, jumping, dead. "Jump" works when running, not when already in the air.
7. **User accounts and connections.** Account: active, locked after 3 wrong passwords, suspended. Network connection: connecting, connected, disconnected.

### Signs you need it
- Many methods start with `if (status == ...) else if (status == ...)`.
- You find bugs like "a delivered order was cancelled" because a rule was missed in one method.
- You can draw the object's life as a state diagram with arrows.

### Don't use it when
- There are only two states with simple rules (for example `isActive`). A boolean is enough.

## 1. The problem
A vending machine behaves differently depending on what is happening: waiting for a coin, has a coin, sold out. A first try uses a variable and `if`s in **every** method:

```java
class VendingMachine {
    String state = "IDLE";

    void insertCoin() {
        if (state.equals("IDLE"))          { state = "HAS_COIN"; }
        else if (state.equals("HAS_COIN")) { System.out.println("Already has a coin"); }
        else if (state.equals("SOLD_OUT")) { System.out.println("Sold out, returning coin"); }
    }
    void pressButton() {
        if (state.equals("IDLE")) ... else if ... else if ...   // again
    }
    void refund() { ...same if-else again... }
}
```

- Every method repeats the `if-else` on `state`.
- Adding one new state ("MAINTENANCE") means editing **every** method.
- It's easy to forget a case, and the rules for one state are spread across the whole class.

## 2. The idea
> **State:** let an object **change its behaviour when its internal state changes**. Each state becomes **its own class**. The main object (the **context**) passes every call to its current state object, and the state objects decide **what happens and what the next state is**.

It looks as if the object changed its class.

**Real life:** a traffic light. "What do I do now?" depends on its colour, and each colour knows which colour comes next.

## 3. State diagram (what the machine does)

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> HasCoin : insertCoin
    HasCoin --> Idle : refund
    HasCoin --> Idle : pressButton [stock > 0]
    HasCoin --> SoldOut : pressButton [last item]
    SoldOut --> Idle : refill
```

## 4. Class diagram (how the code is arranged)

```mermaid
classDiagram
    class State {
        <<interface>>
        +insertCoin(VendingMachine m)
        +pressButton(VendingMachine m)
        +refund(VendingMachine m)
    }
    class IdleState
    class HasCoinState
    class SoldOutState
    class VendingMachine {
        -State state
        -int stock
        +setState(State s)
        +insertCoin()
        +pressButton()
        +refund()
        +refill(int n)
    }
    State <|.. IdleState
    State <|.. HasCoinState
    State <|.. SoldOutState
    VendingMachine o-- State : current state
    IdleState ..> VendingMachine : changes state
```

## 5. Code

```java
interface State {
    void insertCoin(VendingMachine m);
    void pressButton(VendingMachine m);
    void refund(VendingMachine m);
    String name();
}

class IdleState implements State {
    public void insertCoin(VendingMachine m) {
        System.out.println("  Coin accepted");
        m.setState(new HasCoinState());
    }
    public void pressButton(VendingMachine m) { System.out.println("  Insert a coin first"); }
    public void refund(VendingMachine m) { System.out.println("  No coin to return"); }
    public String name() { return "Idle"; }
}

class HasCoinState implements State {
    public void insertCoin(VendingMachine m) { System.out.println("  Already has a coin"); }
    public void pressButton(VendingMachine m) {
        m.releaseItem();
        m.setState(m.getStock() > 0 ? new IdleState() : new SoldOutState());
    }
    public void refund(VendingMachine m) {
        System.out.println("  Coin returned");
        m.setState(new IdleState());
    }
    public String name() { return "HasCoin"; }
}

class SoldOutState implements State {
    public void insertCoin(VendingMachine m) { System.out.println("  Sold out, coin returned"); }
    public void pressButton(VendingMachine m) { System.out.println("  Sold out"); }
    public void refund(VendingMachine m) { System.out.println("  No coin to return"); }
    public String name() { return "SoldOut"; }
}

class VendingMachine {
    private State state;
    private int stock;

    VendingMachine(int stock) {
        this.stock = stock;
        this.state = stock > 0 ? new IdleState() : new SoldOutState();
    }

    void setState(State s) {
        System.out.println("  [" + state.name() + " -> " + s.name() + "]");
        state = s;
    }
    int getStock() { return stock; }
    void releaseItem() { stock--; System.out.println("  Item released, " + stock + " left"); }

    // The context has NO if-else: it passes the call to the current state
    void insertCoin()  { System.out.println("insertCoin");  state.insertCoin(this); }
    void pressButton() { System.out.println("pressButton"); state.pressButton(this); }
    void refund()      { System.out.println("refund");      state.refund(this); }

    void refill(int n) {
        System.out.println("refill " + n);
        stock += n;
        if (state instanceof SoldOutState) setState(new IdleState());
    }
}

public class StateDemo {
    public static void main(String[] args) {
        VendingMachine m = new VendingMachine(1);
        m.pressButton();
        m.insertCoin();
        m.insertCoin();
        m.pressButton();
        m.insertCoin();
        m.refill(5);
        m.insertCoin();
        m.refund();
    }
}
```

Output:

```text
pressButton
  Insert a coin first
insertCoin
  Coin accepted
  [Idle -> HasCoin]
insertCoin
  Already has a coin
pressButton
  Item released, 0 left
  [HasCoin -> SoldOut]
insertCoin
  Sold out, coin returned
refill 5
  [SoldOut -> Idle]
insertCoin
  Coin accepted
  [Idle -> HasCoin]
refund
  Coin returned
  [HasCoin -> Idle]
```

## 6. if-else vs State pattern

| | `if-else` on a variable | State pattern |
|---|---|---|
| Rules for one state | Spread over all methods | In **one** class |
| Add a new state | Edit every method | Add one class, update the states that go to it |
| Invalid transitions | Easy to forget | Each state lists what it allows |
| Code size | Smaller for 2–3 states | More classes |

## 7. When to use it
- An object behaves very differently depending on its state, and there are **many states**.
- Methods are full of `switch (state)` or `if (status == ...)`.
- Real examples: order status (Placed → Paid → Shipped → Delivered / Cancelled), ATM, traffic light, document workflow (Draft → Review → Published), media player (Playing / Paused / Stopped), elevator, TCP connection.

| Pros | Cons |
|---|---|
| Removes big conditionals | More classes |
| Each state's rules in one place (Single Responsibility) | States may need to know each other (to set the next one) |
| Easy to add states (Open/Closed) | Overkill for 2 simple states |

## 8. Interview questions
1. **State vs Strategy?** Same structure. In **Strategy** the **client** picks the behaviour and it rarely changes by itself; strategies don't know each other. In **State** the object moves **between** states on its own, and each state knows the next one.
2. **Who changes the state: the context or the state classes?** Either. Here the states do it (`m.setState(...)`), which keeps the transition rules next to the behaviour. If the context does it, the transition table is in one place.
3. **Should state objects be created every time?** Not needed. If a state has no fields, keep one shared instance of each (they can be singletons, or enum constants).
4. **Can you write it with an enum?** Yes: an `enum State { IDLE { ... }, HAS_COIN { ... } }` where each constant overrides abstract methods. Good for small, fixed state machines.
5. **Where is it used in LLD questions?** Vending machine, ATM, elevator, parking-lot ticket status, order lifecycle.

## 9. Try yourself
1. Add a `MaintenanceState`: every action prints "Under maintenance". Add `startMaintenance()` and `endMaintenance()`.
2. Model an `Order` with states `Placed`, `Paid`, `Shipped`, `Delivered`, `Cancelled`, and actions `pay()`, `ship()`, `deliver()`, `cancel()`. A delivered order can't be cancelled.
3. Write a `MediaPlayer` with `Playing`, `Paused` and `Stopped` states, and buttons `play()`, `pause()`, `stop()`.
