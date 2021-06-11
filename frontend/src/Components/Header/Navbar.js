import React, { useState, useEffect } from 'react'
import { getToken, getUser, removeUserSession } from '../Common/Auth/Sessions';
import { 
    Facebook, 
    Twitter, 
    Instagram, 
    Search, 
    Menu, 
    // AccountCircle, 
    // ExitToApp, 
    // DoubleArrow
} from '@material-ui/icons';
import { Link } from 'react-router-dom'
import request from '../Common/HttpRequests'
import Toggle from '../../themes/Toggle'
import ScrollTop from "react-scrolltop-button";
import { ArrowUpward } from '@material-ui/icons';

const Navbar = ({theme, toggleTheme}) => {
    const [categoryList, setCategoryList] = useState([])
    const [wallet, setWallet] = useState([])
    const [scroll, setScroll] = useState(false)
    const [temp, setTemp] = useState(0)

    useEffect(()=>{
        setInterval(()=>{
            setTemp((prevTemp)=>prevTemp+1)
        }, 2000)
    }, [])

    useEffect(()=>{
        getwallet()
    }, [temp])


    const getwallet = () => {
        if (getUser()) {
            request.getWallet().then(res => setWallet(res))
        }
    }

    useEffect(() => {
        if (categoryList.length === 0) {
            request.getCategory().then(res => { setCategoryList(res) })
        }
        window.addEventListener("scroll", handleScroll);
    }, [])

    
    const handleScroll = () => {
        if (window.scrollY > 65) {
            setScroll(true)
        } else {
            setScroll(false)
        }
    };
    let scrollStyle
    scrollStyle = scroll === true? 
    scrollStyle = {
        position: 'fixed',
        width: '-webkit-fill-available'
    } 
    : 
    scrollStyle = {
        width: '-webkit-fill-available'
    }


    return (
        <>
            {/* <div className="overlayer" id="overlayer">
                <div className="loader">
                    <div className="loader-inner"></div>
                </div>
            </div> */}
        {/* <a href="#0" className="scrollToTop"><i className="fas fa-angle-up"></i></a>
        <div className="overlay"></div> */}
    {/* <!--============= ScrollToTop Section Ends Here =============--> */}


    {/* <!--============= Header Section Starts Here =============--> */}
            <header>
                <div className="header-top">
                    <div className="container">
                        <div className="header-top-wrapper">
                            <ul className="customer-support">
                                <li>
                                    <a href="#0" className="mr-3"><i className="fas fa-phone-alt"></i><span className="ml-2 d-none d-sm-inline-block">Customer Support</span></a>
                                </li>
                                <li>
                                    <i className="fas fa-globe"></i>
                                    <select name="language" className="select-bar">
                                        <option value="en">En</option>
                                        <option value="fr">Fr</option>
                                    </select>
                                </li>
                            </ul>
                            <ul className="cart-button-area">
                                <li>
                                    <a href="#0" className="cart-button"><i className="flaticon-shopping-basket"></i><span className="amount">08</span></a>
                                </li>
                                <li>
                                    <a href="sign-in.html" className="user-button"><i className="flaticon-user"></i></a>
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <div className="header-bottom">
                    <div className="container">
                        <div className="header-wrapper">
                            <div className="logo">
                                <a href="index.html">
                                    {/* <!-- <img src="http://188.225.18.145/assets/images/logo/logo.png" alt="logo"> --> */}
                                    <span style={{fontSize: 25, fontWeight: 'bold', color: 'white',}}>XDeal</span>
                                </a>
                            </div>
                            <ul className="menu ml-auto">
                                <li>
                                    <a href="#0">Home</a>
                                    <ul className="submenu">
                                        <li>
                                            <a href="index.html">Home Page One</a>
                                        </li>
                                        <li>
                                            <a href="index-2.html">Home Page Two</a>
                                        </li>
                                        <li>
                                            <a href="index-3.html">Home Page Three</a>
                                        </li>
                                        <li>
                                            <a href="index-4.html">Home Page Four</a>
                                        </li>
                                        <li>
                                            <a href="index-5.html">Home Page Five</a>
                                        </li>
                                    </ul>
                                </li>
                                <li>
                                    <a href="product.html">Enchères</a>
                                </li>
                                <li>
                                    <a href="#0">Pages</a>
                                    <ul className="submenu">
                                        <li>
                                            <a href="#0">Produit</a>
                                            <ul className="submenu">
                                                <li>
                                                    <a href="product.html">Product Page 1</a>
                                                </li>
                                                <li>
                                                    <a href="product-2.html">Product Page 2</a>
                                                </li>
                                                <li>
                                                    <a href="product-details.html">Product Details</a>
                                                </li>
                                            </ul>
                                        </li>
                                        <li>
                                            <a href="#0">Profil</a>
                                            <ul className="submenu">
                                                <li>
                                                    <a href="sign-up.html">Sign Up</a>
                                                </li>
                                                <li>
                                                    <a href="sign-in.html">Sign In</a>
                                                </li>
                                            </ul>
                                        </li>
                                        <li>
                                            <a href="#0">Console</a>
                                            <ul className="submenu">
                                                <li>
                                                    <a href="dashboard.html">Dashboard</a>
                                                </li>
                                                <li>
                                                    <a href="profile.html">Personal Profile</a>
                                                </li>
                                                <li>
                                                    <a href="my-bid.html">My Bids</a>
                                                </li>
                                                <li>
                                                    <a href="winning-bids.html">Winning Bids</a>
                                                </li>
                                                <li>
                                                    <a href="notifications.html">My Alert</a>
                                                </li>
                                                <li>
                                                    <a href="my-favorites.html">My Favorites</a>
                                                </li>
                                                <li>
                                                    <a href="referral.html">Referrals</a>
                                                </li>
                                            </ul>
                                        </li>
                                        <li>
                                            <a href="about.html">À propos de nous</a>
                                        </li>
                                        <li>
                                            <a href="faqs.html">Faqs</a>
                                        </li>
                                        <li>
                                            <a href="error.html">404 Error</a>
                                        </li>
                                    </ul>
                                </li>
                                <li>
                                    <a href="contact.html">Contacts</a>
                                </li>
                            </ul>
                            <form className="search-form">
                                <input type="text" placeholder="Search for brand, model...."/>
                                <button type="submit"><i className="fas fa-search"></i></button>
                            </form>
                            <div className="search-bar d-md-none">
                                <a href="#0"><i className="fas fa-search"></i></a>
                            </div>
                            <div className="header-bar d-lg-none">
                                <span></span>
                                <span></span>
                                <span></span>
                            </div>
                        </div>
                    </div>
                </div>
            </header>
        </>
    )
}
export default Navbar;


{/* <ScrollTop
    text="top"
    distance={100}
    breakpoint={768}
    style={{ backgroundColor: "#ff8612", color: 'white', borderColor: 'white', elevation: 5, display: 'flex', justifyContent: 'center', alignItems: 'center' }}
    className="scroll-your-role"
    speed={1000}
    target={75}
    icon={<ArrowUpward/>}
/> */}