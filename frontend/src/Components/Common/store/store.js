import React, { createContext, useReducer } from 'react';

const initialState = {
    contacts: [{
            id: "098",
            name: "Diana Prince",
            email: "diana@us.army.mil"
        },
        {
            id: "099",
            name: "Bruce Wayne",
            email: "bruce@batmail.com"
        },
        {
            id: "100",
            name: "Clark Kent",
            email: "clark@metropolitan.com"
        }
    ],
    loading: false,
    error: null
}
const store = createContext(initialState);
const { Provider } = store;

const StateProvider = ({ children }) => {
    const [state, dispatch] = useReducer((state, action) => {
        switch (action.type) {
            case "ADD_CONTACT":
                return {
                    contacts: [...state.contacts, action.payload]
                };
            case "DEL_CONTACT":
                return {
                    contacts: state.contacts.filter(
                        contact => contact.id !== action.payload
                    )
                };
            case "START":
                return {
                    loading: true
                };
            case "COMPLETE":
                return {
                    loading: false
                };
            default:
                throw new Error();
        }
    }, initialState);

    return <Provider value={{ state, dispatch }}>{children}</Provider>;
};

export { store, StateProvider }