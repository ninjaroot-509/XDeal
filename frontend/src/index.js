import React from 'react';
import ReactDOM from 'react-dom';
import App from './App';
import * as serviceWorker from './serviceWorker';
// import { StateProvider } from './Components/Common/store/store.js';

ReactDOM.render(
  <React.StrictMode>
    {/* <StateProvider> */}
      <App />
    {/* </StateProvider> */}
  </React.StrictMode>,
  document.getElementById('root')
);

serviceWorker.unregister();
