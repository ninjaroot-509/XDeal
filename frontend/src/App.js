import React from 'react';
import './css/App.css';
import './css/bootstrap.min.css';
import './css/animate.css';
import './css/nice-select.css';
import './css/owl.min.css';
import './css/magnific-popup.css';
import './css/jquery-ui.min.css';
import 'owl.carousel/dist/assets/owl.carousel.css';
import 'owl.carousel/dist/assets/owl.theme.default.css';
// import 'bootswatch/dist/materia/bootstrap.min.css';
// import history from './history';
// import { Router } from "react-router";
import { Route, Switch, HashRouter as Router } from 'react-router-dom'

import Home from './Views/Home';
import BidDetail from './Views/BidDetail';
import ProdDetail from './Views/ProdDetail';
import Navbar from './Components/Header/Navbar';
import NotFound from './Views/NotFound';
// import Categories from './Views/Categories';
import Login from './Views/Login';
import Register from './Views/Register';
import PrivateRoute from './Components/Common/Auth/PrivateRoute';
import ResgisterRoute from './Components/Common/Auth/ResgisterRoute';
import PublicRoute from './Components/Common/Auth/PublicRoute';
import { getToken } from './Components/Common/Auth/Sessions'
// import UserPage from './Views/UserPage';
// import ProfileUpdate from './Views/ProfileUpdate';
// import DepotWallet from './Views/DepotWallet';
// import Convertir from './Views/Convertir';
// import RetraitWallet from './Views/RetraitWallet';
// import SpinHome from './Views/SpinHome';
import { ToastProvider } from 'react-toast-notifications';
import { ThemeProvider } from 'styled-components';
import { lightTheme, darkTheme } from './themes/theme';
import { GlobalStyles } from './themes/global';
import { useDarkMode } from './themes/useDarkMode';
import 'moment/locale/fr'

function App() {
  const [theme, toggleTheme] = useDarkMode();
  const themeMode = theme === 'light' ? lightTheme : darkTheme;
  
  return (
    <ThemeProvider theme={themeMode}>
      <ToastProvider>
        <Router>
          <GlobalStyles />
          {/* {getToken()? */}
            <Navbar toggleTheme={toggleTheme} theme={theme}/>
          {/* //   :
          //   ''
          // } */}
          
          <Switch>
            <PrivateRoute exact path="/" component={Home} />
            <PrivateRoute exact path="/enchere/:id" component={BidDetail} />
            <PrivateRoute exact path="/produit/:id" component={ProdDetail} />
            {/* <PrivateRoute exact path="/spin" component={SpinHome} />
            <PrivateRoute path="/category/:id" component={Categories} /> */}
            <PublicRoute path="/login" component={Login} />
            <ResgisterRoute path="/register" component={Register} />
            {/* <PrivateRoute path="/mon-profile" component={UserPage} />
            <PrivateRoute path="/profile-edite/" component={ProfileUpdate} />
            <PrivateRoute path="/depot/moncash/" component={DepotWallet} />
            <PrivateRoute path="/convertir/" component={Convertir} />
            <PrivateRoute path="/retrait/moncash/" component={RetraitWallet} /> */}
            <Route component={NotFound} />
          </Switch>
        </Router>
      </ToastProvider>
    </ThemeProvider>
  );
}

export default App;
