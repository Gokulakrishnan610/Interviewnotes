# 09 – Observer Pattern

**Family:** Behavioural · **Practice:** [NeetCode – Observer](https://neetcode.io/problems/observer/question)

## Real-world scenarios (read this first)

> **In short:** use an Observer when **one thing changes** and **many other things must react**, and the thing that changes should not need to know who is listening.

### Where you will use it
1. **Order status updates (Swiggy, Amazon).** When an order moves to "Out for delivery", the customer app, the SMS service, the restaurant screen and the analytics system must all be told. Each one subscribes to the order.
2. **Stock price and crypto alerts.** Thousands of users watch a stock. When the price changes, every watcher is notified, and each checks its own alert rule.
3. **YouTube / Instagram / newsletter subscriptions.** A channel posts; all subscribers get a notification. Users subscribe and unsubscribe any time.
4. **UI events.** A button click must update the form, save data and close a dialog. In Swing / Android you add listeners: `button.addActionListener(...)`, `setOnClickListener(...)`.
5. **Live dashboards and chat.** A new message in a group chat goes to every member online. A cricket score update goes to every open scoreboard.
6. **Inventory "notify me when back in stock".** Users who clicked the button are the observers; when stock goes above 0, they are notified and removed from the list.
7. **Between modules of one app.** After "user registered", send a welcome email, create a wallet and give a coupon, without the registration code knowing about any of them (Spring `ApplicationEvent`).

### Signs you need it
- After a change, you call 4–5 unrelated classes one by one, and that list keeps growing.
- Listeners must be added or removed while the program runs.
- Other objects are checking ("polling") again and again for a change.

### Don't use it when
- Only one fixed object ever needs to know. A direct method call is clearer and easier to debug.

## 1. The problem
A YouTube channel uploads a video. Many people must be told: by app notification, by email, by SMS. A first try:

```java
class Channel {
    void upload(String title) {
        appNotifier.notify(title);
        emailSender.send(title);
        smsSender.send(title);    // add a new way to notify → edit Channel again
    }
}
```

- `Channel` knows about **every** notifier. Tight coupling.
- You can't add or remove listeners at run time.
- The other option, each user asking "any new video?" every second (**polling**), wastes work.

## 2. The idea
> **Observer:** an object (the **subject**) keeps a list of **observers**. When its state changes, it **notifies** all of them automatically. Observers can **subscribe** and **unsubscribe** at any time.

Also called **Publish–Subscribe** (pub-sub) or **event listener**.

**Real life:** subscribing to a newspaper. You don't go to the press each morning. The paper comes to everyone on the list. Cancel, and it stops.

## 3. Class diagram

```mermaid
classDiagram
    class Subject {
        <<interface>>
        +subscribe(Observer o)
        +unsubscribe(Observer o)
        +notifyObservers(String event)
    }
    class Observer {
        <<interface>>
        +update(String channel, String video)
    }
    class YouTubeChannel {
        -String name
        -List~Observer~ subscribers
        +upload(String title)
    }
    class AppUser {
        -String name
        +update(String channel, String video)
    }
    class EmailSubscriber {
        -String email
        +update(String channel, String video)
    }
    Subject <|.. YouTubeChannel
    Observer <|.. AppUser
    Observer <|.. EmailSubscriber
    YouTubeChannel o-- "many" Observer : notifies
```

The subject knows only the `Observer` **interface**, never the concrete classes. This is **loose coupling**.

## 4. Code

```java
import java.util.ArrayList;
import java.util.List;

interface Observer {
    void update(String channel, String video);
}

interface Subject {
    void subscribe(Observer o);
    void unsubscribe(Observer o);
    void notifyObservers(String video);
}

class YouTubeChannel implements Subject {
    private final String name;
    private final List<Observer> subscribers = new ArrayList<>();

    YouTubeChannel(String name) { this.name = name; }

    public void subscribe(Observer o) { subscribers.add(o); }
    public void unsubscribe(Observer o) { subscribers.remove(o); }

    public void notifyObservers(String video) {
        for (Observer o : subscribers) o.update(name, video);
    }

    void upload(String title) {
        System.out.println(name + " uploaded: " + title);
        notifyObservers(title);                         // the state changed → tell everyone
    }
}

class AppUser implements Observer {
    private final String name;
    AppUser(String name) { this.name = name; }
    public void update(String channel, String video) {
        System.out.println("  [App] " + name + ": new video '" + video + "' on " + channel);
    }
}

class EmailSubscriber implements Observer {
    private final String email;
    EmailSubscriber(String email) { this.email = email; }
    public void update(String channel, String video) {
        System.out.println("  [Email] to " + email + ": " + channel + " posted '" + video + "'");
    }
}

public class ObserverDemo {
    public static void main(String[] args) {
        YouTubeChannel channel = new YouTubeChannel("JavaWithRavi");
        Observer priya = new AppUser("Priya");
        Observer arun = new AppUser("Arun");
        Observer mail = new EmailSubscriber("team@mail.com");

        channel.subscribe(priya);
        channel.subscribe(arun);
        channel.subscribe(mail);
        channel.upload("Singleton in 10 minutes");

        channel.unsubscribe(arun);
        channel.upload("Observer pattern");

        // Java 8: Observer has one method, so a lambda works too
        channel.subscribe((ch, v) -> System.out.println("  [Log] " + ch + " -> " + v));
        channel.upload("State pattern");
    }
}
```

Output:

```text
JavaWithRavi uploaded: Singleton in 10 minutes
  [App] Priya: new video 'Singleton in 10 minutes' on JavaWithRavi
  [App] Arun: new video 'Singleton in 10 minutes' on JavaWithRavi
  [Email] to team@mail.com: JavaWithRavi posted 'Singleton in 10 minutes'
JavaWithRavi uploaded: Observer pattern
  [App] Priya: new video 'Observer pattern' on JavaWithRavi
  [Email] to team@mail.com: JavaWithRavi posted 'Observer pattern'
JavaWithRavi uploaded: State pattern
  [App] Priya: new video 'State pattern' on JavaWithRavi
  [Email] to team@mail.com: JavaWithRavi posted 'State pattern'
  [Log] JavaWithRavi -> State pattern
```

Arun stopped getting updates after unsubscribing.

## 5. Flow

```mermaid
sequenceDiagram
    participant Channel
    participant Priya
    participant Email
    Priya->>Channel: subscribe()
    Email->>Channel: subscribe()
    Channel->>Channel: upload("Observer pattern")
    Channel->>Priya: update(...)
    Channel->>Email: update(...)
```

## 6. Push vs pull

| | Push | Pull |
|---|---|---|
| How | The subject sends the data in `update(data)` | The subject sends itself; the observer calls getters |
| Example | `update(channel, video)` above | `update(Subject s)` then `s.getLatestVideo()` |
| Good when | Observers need the same small data | Observers need different parts of a big state |

## 7. When to use it
- One change must update **many** other objects, and you don't know how many.
- Event systems: button clicks, stock price alerts, chat messages, order status updates.
- You want the sender and the receivers to be **loosely coupled**.

| Pros | Cons |
|---|---|
| Add or remove observers at run time | Observers are notified in a random-feeling order |
| Subject doesn't depend on concrete observers (Open/Closed) | Forgetting to unsubscribe causes **memory leaks** |
| No polling | One slow observer slows everyone (unless async) |

**In Java and frameworks:** `ActionListener` in Swing (`button.addActionListener(...)`), `PropertyChangeListener`, `java.util.concurrent.Flow` (reactive streams), Spring's `ApplicationEvent` and `@EventListener`. `java.util.Observable` exists but is **deprecated** since Java 9.

## 8. Interview questions
1. **What is the "lapsed listener" problem?** An observer that is never unsubscribed stays in the subject's list, so it is never garbage-collected: a memory leak.
2. **Observer vs Pub-Sub?** In classic Observer the subject keeps the list and calls observers directly. In Pub-Sub (Kafka, RabbitMQ) a **broker** sits in the middle, so publishers and subscribers don't know each other at all.
3. **How would you make notification asynchronous?** Call each `update` on an `ExecutorService`, or put events on a queue.
4. **What if an observer throws an exception?** It may stop the loop and the other observers miss the event. Catch exceptions per observer.
5. **Why is `java.util.Observable` deprecated?** It's a class, not an interface (you must extend it), it isn't thread-safe, and its event model is too limited.

## 9. Try yourself
1. Write a `Stock` subject with `setPrice(double)`. Observers: `MobileAlert` (prints if price drops below a limit) and `PriceLogger` (prints every change).
2. Change the code to **pull** style: `update(YouTubeChannel c)` and a `getLatestVideo()` getter.
3. Add a `WeatherStation` with `temperature` and `humidity`, and two displays: `CurrentDisplay` and `AverageDisplay`.
