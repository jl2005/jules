package com.example;

/**
 * This is the Javadoc for MyComponent.
 */
public class MyComponent {

    /**
     * This is the Javadoc for doSomething.
     */
    public void doSomething() {
        System.out.println("Doing something.");
    }

    public void doSomethingElse(String parameter) {
        System.out.println("Doing something else with: " + parameter);
    }

    /**
     * This method is not documented in the markdown.
     */
    public void undocumentedMethod() {
        System.out.println("This method is a secret.");
    }
}
