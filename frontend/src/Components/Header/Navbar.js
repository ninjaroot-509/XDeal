import React, { useState, useEffect, useRef, useContext } from 'react'
import { getToken, getUser, removeUserSession } from '../Common/Auth/Sessions';
import { Link } from 'react-router-dom'
import request from '../Common/HttpRequests'
import Toggle from '../../themes/Toggle'
import ScrollTop from "react-scrolltop-button";
import { ArrowUpward } from '@material-ui/icons';

const Navbar = ({theme, toggleTheme}) => {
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
                <div className="header-top" ref={scrollTop}>
                    <div className="container">
                        <div className="header-top-wrapper">
                            <ul className="customer-support">
                                <li>
                                    <Link to="/" className="mr-3"><i className="fas fa-phone-alt"></i><span className="ml-2 d-none d-sm-inline-block">Service client&egrave;le</span></Link>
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
                                    <Link to="/mon-profile" className="user-button"><i className="fas fa-user"></i></Link>
                                </li>
                            </ul>
                        </div>
                    </div>
                </div>
                <div className={`header-bottom ${scroll}`}>
                    <div className="container">
                        <div className="header-wrapper">
                            <div className="logo">
                                <Link to="/">
                                    {/* <!-- <img src="http://188.225.18.145/assets/images/logo/logo.png" alt="logo"> --> */}
                                    <span style={{fontSize: 25, fontWeight: 'bold', color: 'white',}}>UpDeal</span>
                                </Link>
                            </div>
                            <ul className={`menu ml-auto ${menu}`}>
                                <li>
                                    <Link to="/">Acceuil</Link>
                                </li>
                                <li>
                                    <Link to="/">Marketplace</Link>
                                </li>
                                                                        
                                {/* <li>
                                    <Link to="/">Mes favoris</Link>
                                </li> */}
                                            
                                <li>
                                    <Link to="/">Profile</Link>
                                </li>

                                <li>
                                    <Link to="/">À propos</Link>
                                </li>

                                <li>
                                    <Link to="/">Faqs</Link>
                                </li>

                                <li>
                                    <Link to="/">Contacts</Link>
                                </li>
                            </ul>
                            <form className={`search-form ${search}`}>
                                <input type="text" placeholder="Recherche de marque, modèle...."/>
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
                        <span style={{fontSize: 35, fontWeight: 'bold', color: 'white',}}>UpDeal</span>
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