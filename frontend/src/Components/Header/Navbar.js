import React, { useState, useEffect, useRef } from 'react'
import { getToken, getUser, removeUserSession } from '../Common/Auth/Sessions';
import { Link } from 'react-router-dom'
import request from '../Common/HttpRequests'
import Toggle from '../../themes/Toggle'
import ScrollTop from "react-scrolltop-button";
import { ArrowUpward } from '@material-ui/icons';

const Navbar = ({theme, toggleTheme}) => {
    const [categoryList, setCategoryList] = useState([])
    const [wallet, setWallet] = useState([])
    const [scroll, setScroll] = useState('')
    const [menu, setMenu] = useState('')
    const [search, setSearch] = useState('')
    const [basket, setBasket] = useState('')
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
        if (getToken()) {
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
            setScroll('active')
        } else {
            setScroll('')
        }
    };

    const handleMenu = () => {
        if (menu === 'active') {
            setMenu('')
        } else {
            setMenu('active')
        }
    };

    const toggleSearch = () => {
        if (search === 'active') {
            setSearch('')
        } else {
            setSearch('active')
        }
    };

    const toggleBasket = () => {
        if (basket === 'active') {
            setBasket('')
        } else {
            setBasket('active')
        }
    };

    const scrollTop = useRef(null)

    const executeScroll = () => scrollTop.current.scrollIntoView()

    return (
        <>
            {/* <div className="overlayer" id="overlayer">
                <div className="loader">
                    <div className="loader-inner"></div>
                </div>
            </div> */}
        <button type="button" onClick={executeScroll} className={`scrollToTop ${scroll}`}><i className="fas fa-angle-up"></i></button>
        <div className={`overlay ${menu}`}></div>
    {/* <!--============= ScrollToTop Section Ends Here =============--> */}


    {/* <!--============= Header Section Starts Here =============--> */}
            <header>
                <div className="header-top">
                    <div className="container">
                        <div className="header-top-wrapper">
                            <ul className="customer-support">
                                <li>
                                    <Link to="/" className="mr-3"><i className="fas fa-phone-alt"></i><span className="ml-2 d-none d-sm-inline-block">Customer Support</span></Link>
                                </li>
                                <li>
                                    <i className="fas fa-wallet"></i> <span className="wallet">{Math.round(wallet.montant)} {wallet.montant > 1? 'Gourdes' : 'Gourde'}</span>
                                </li>
                            </ul>
                            <ul className="cart-button-area">
                                <li>
                                    <button onClick={toggleBasket} className="cart-button"><i className="fas fa-shopping-basket"></i><span className="amount">08</span></button>
                                </li>
                                <li>
                                    <Link to="sign-in.html" className="user-button"><i className="fas fa-user"></i></Link>
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <div className={`header-bottom ${scroll}`} ref={scrollTop}>
                    <div className="container">
                        <div className="header-wrapper">
                            <div className="logo">
                                <Link to="/">
                                    {/* <!-- <img src="http://188.225.18.145/assets/images/logo/logo.png" alt="logo"> --> */}
                                    <span style={{fontSize: 25, fontWeight: 'bold', color: 'white',}}>XDeal</span>
                                </Link>
                            </div>
                            <ul className={`menu ml-auto ${menu}`}>
                                <li>
                                    <Link to="/">Home</Link>
                                    <ul className="submenu">
                                        <li>
                                            <Link to="/">Home Page One</Link>
                                        </li>
                                        <li>
                                            <Link to="index-2.html">Home Page Two</Link>
                                        </li>
                                        <li>
                                            <Link to="index-3.html">Home Page Three</Link>
                                        </li>
                                        <li>
                                            <Link to="index-4.html">Home Page Four</Link>
                                        </li>
                                        <li>
                                            <Link to="index-5.html">Home Page Five</Link>
                                        </li>
                                    </ul>
                                </li>
                                <li>
                                    <Link to="product.html">Enchères</Link>
                                </li>
                                <li>
                                    <Link to="/">Pages</Link>
                                    <ul className="submenu">
                                        <li>
                                            <Link to="/">Produit</Link>
                                            <ul className="submenu">
                                                <li>
                                                    <Link to="product.html">Product Page 1</Link>
                                                </li>
                                                <li>
                                                    <Link to="product-2.html">Product Page 2</Link>
                                                </li>
                                                <li>
                                                    <Link to="product-details.html">Product Details</Link>
                                                </li>
                                            </ul>
                                        </li>
                                        <li>
                                            <Link to="/">Profil</Link>
                                            <ul className="submenu">
                                                <li>
                                                    <Link to="sign-up.html">Sign Up</Link>
                                                </li>
                                                <li>
                                                    <Link to="sign-in.html">Sign In</Link>
                                                </li>
                                            </ul>
                                        </li>
                                        <li>
                                            <Link to="/">Console</Link>
                                            <ul className="submenu">
                                                <li>
                                                    <Link to="dashboard.html">Dashboard</Link>
                                                </li>
                                                <li>
                                                    <Link to="profile.html">Personal Profile</Link>
                                                </li>
                                                <li>
                                                    <Link to="my-bid.html">My Bids</Link>
                                                </li>
                                                <li>
                                                    <Link to="winning-bids.html">Winning Bids</Link>
                                                </li>
                                                <li>
                                                    <Link to="notifications.html">My Alert</Link>
                                                </li>
                                                <li>
                                                    <Link to="my-favorites.html">My Favorites</Link>
                                                </li>
                                                <li>
                                                    <Link to="referral.html">Referrals</Link>
                                                </li>
                                            </ul>
                                        </li>
                                        <li>
                                            <Link to="about.html">À propos de nous</Link>
                                        </li>
                                        <li>
                                            <Link to="faqs.html">Faqs</Link>
                                        </li>
                                        <li>
                                            <Link to="error.html">404 Error</Link>
                                        </li>
                                    </ul>
                                </li>
                                <li>
                                    <Link to="contact.html">Contacts</Link>
                                </li>
                            </ul>
                            <form className={`search-form ${search}`}>
                                <input type="text" placeholder="Search for brand, model...."/>
                                <button type="submit"><i className="fas fa-search"></i></button>
                            </form>
                            <div className="search-bar d-md-none">
                                <button type="button" style={{color: 'white'}} onClick={toggleSearch}><i className="fas fa-search"></i></button>
                            </div>
                            <div className={`header-bar d-lg-none ${menu}`} onClick={handleMenu}>
                                <span></span>
                                <span></span>
                                <span></span>
                            </div>
                        </div>
                    </div>
                </div>
            </header>
            {/* <!--============= Cart Section Starts Here =============--> */}
            <div className={`cart-sidebar-area ${basket}`}>
                <div className="top-content">
                    <Link to="/">
                        {/* <!-- <img src="http://188.225.18.145/assets/images/logo/logo.png" alt="logo"> --> */}
                        <span style={{fontSize: 35, fontWeight: 'bold', color: 'white',}}>XDeal</span>
                    </Link>
                    <span className="side-sidebar-close-btn" onClick={toggleBasket}><i className="fas fa-times"></i></span>
                </div>
                <div className="bottom-content">
                    <div className="cart-products">
                        <h4 className="title">Panier</h4>
                        <div className="single-product-item">
                            <div className="thumb">
                                <Link to="/"><img src="http://188.225.18.145/assets/images/shop/shop01.jpg" alt="shop"/></Link>
                            </div>
                            <div className="content">
                                <h4 className="title"><Link to="/">Color Pencil</Link></h4>
                                <div className="price"><span className="pprice">$80.00</span> <del className="dprice">$120.00</del></div>
                                <Link to="#" className="remove-cart">Effacer</Link>
                            </div>
                        </div>
                        <div className="single-product-item">
                            <div className="thumb">
                                <Link to="/"><img src="http://188.225.18.145/assets/images/shop/shop02.jpg" alt="shop"/></Link>
                            </div>
                            <div className="content">
                                <h4 className="title"><Link to="/">Water Pot</Link></h4>
                                <div className="price"><span className="pprice">$80.00</span> <del className="dprice">$120.00</del></div>
                                <Link to="#" className="remove-cart">Effacer</Link>
                            </div>
                        </div>
                        <div className="single-product-item">
                            <div className="thumb">
                                <Link to="/"><img src="http://188.225.18.145/assets/images/shop/shop03.jpg" alt="shop"/></Link>
                            </div>
                            <div className="content">
                                <h4 className="title"><Link to="/">Art Paper</Link></h4>
                                <div className="price"><span className="pprice">$80.00</span> <del className="dprice">$120.00</del></div>
                                <Link to="#" className="remove-cart">Effacer</Link>
                            </div>
                        </div>
                        <div className="single-product-item">
                            <div className="thumb">
                                <Link to="/"><img src="http://188.225.18.145/assets/images/shop/shop04.jpg" alt="shop"/></Link>
                            </div>
                            <div className="content">
                                <h4 className="title"><Link to="/">Stop Watch</Link></h4>
                                <div className="price"><span className="pprice">$80.00</span> <del className="dprice">$120.00</del></div>
                                <Link to="#" className="remove-cart">Remove</Link>
                            </div>
                        </div>
                        <div className="single-product-item">
                            <div className="thumb">
                                <Link to="/"><img src="http://188.225.18.145/assets/images/shop/shop05.jpg" alt="shop"/></Link>
                            </div>
                            <div className="content">
                                <h4 className="title"><Link to="/">Comics Book</Link></h4>
                                <div className="price"><span className="pprice">$80.00</span> <del className="dprice">$120.00</del></div>
                                <Link to="#" className="remove-cart">Effacer</Link>
                            </div>
                        </div>
                        <div className="btn-wrapper text-center">
                            <Link to="/" className="custom-button"><span>Ordonnance</span></Link>
                        </div>
                    </div>
                </div>
            </div>
            {/* <!--============= Cart Section Ends Here =============--> */}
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